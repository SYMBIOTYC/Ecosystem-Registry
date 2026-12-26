import csv
import re
import unittest
from pathlib import Path

import yaml


ROOT = Path(__file__).resolve().parents[1]


class CanonicalRegistryIntegrityTests(unittest.TestCase):
    def test_asset_csv_has_stable_unique_ids_and_thirteen_columns(self):
        with (ROOT / "registry" / "records.csv").open(encoding="utf-8", newline="") as stream:
            rows = list(csv.DictReader(stream))
        self.assertEqual(len(rows), 72)
        self.assertTrue(all(len(row) == 13 for row in rows))
        ids = [row["id"] for row in rows]
        self.assertEqual(len(ids), len(set(ids)))
        self.assertTrue(all(row["id"] and row["name"] and row["type"] for row in rows))

    def test_partner_catalog_and_tools_are_separate_asset_records(self):
        with (ROOT / "registry" / "records.csv").open(encoding="utf-8", newline="") as stream:
            rows = {row["id"]: row for row in csv.DictReader(stream)}
        self.assertEqual(rows["CATALOG-AWESOME-SELFHOSTED"]["type"], "Integration")
        for tool_id in [
            "TOOL-SEARXNG",
            "TOOL-MEILISEARCH",
            "TOOL-OPENSEARCH",
            "TOOL-OLLAMA",
            "TOOL-OPEN-WEBUI",
            "TOOL-FORGEJO",
        ]:
            self.assertEqual(rows[tool_id]["type"], "Tool")
            self.assertEqual(rows[tool_id]["parent_id"], "CATALOG-AWESOME-SELFHOSTED")
            self.assertIn("contract_only", rows[tool_id]["evidence_note"].lower())

    def test_tool_registry_references_resolve_and_remain_non_callable(self):
        registry = yaml.safe_load((ROOT / "registry" / "tools.yaml").read_text(encoding="utf-8"))
        tools = {tool["id"]: tool for tool in registry["tools"]}
        skills = {skill["id"]: skill for skill in registry["skills"]}
        self.assertEqual(len(tools), 8)
        self.assertEqual(len(skills), 9)
        self.assertEqual(registry["catalog_sources"][0]["data_revision"], "11bb4605f128bdf6f759bdbcb4eebb1876349f14")
        invocation_ids = set()
        for tool in tools.values():
            if tool["id"] == "tool.symbiotyc-group":
                self.assertEqual(tool["status"], "configured")
                self.assertEqual(tool["deployment_status"], "partially_deployed_unverified")
                for invocation in tool["invocations"]:
                    self.assertIn(invocation["status"], {"deployed_unverified", "source_only"})
                    self.assertNotIn(invocation["id"], invocation_ids)
                    invocation_ids.add(invocation["id"])
            elif tool["id"] == "tool.symbiotyc-amphetamin-mcp":
                self.assertEqual(tool["status"], "configured")
                self.assertEqual(tool["deployment_status"], "deployed_unverified")
                self.assertEqual(tool["adapter"], "streamable_http_mcp")
                self.assertTrue(all(invocation["side_effect"] == "read" for invocation in tool["invocations"]))
                self.assertTrue(all(invocation["status"] == "deployed_unverified" for invocation in tool["invocations"]))
                for invocation in tool["invocations"]:
                    self.assertNotIn(invocation["id"], invocation_ids)
                    invocation_ids.add(invocation["id"])
            else:
                self.assertEqual(tool["status"], "discovered")
                self.assertEqual(tool["deployment_status"], "unverified")
                for invocation in tool["invocations"]:
                    self.assertEqual(invocation["status"], "contract_only")
                    self.assertNotIn(invocation["id"], invocation_ids)
                    invocation_ids.add(invocation["id"])
        self.assertEqual(len(invocation_ids), 20)

        for skill in skills.values():
            if skill["id"].startswith("skill.symbiotyc.group-") or skill["id"] == "skill.symbiotyc.amphetamin-read":
                self.assertEqual(skill["status"], "configured")
            else:
                self.assertEqual(skill["status"], "proposed")
            for tool_id in skill.get("requires_tools", []):
                self.assertIn(tool_id, tools)
            for tool_id in skill.get("requires_any_tools", []):
                self.assertIn(tool_id, tools)
            referenced = list(skill.get("requires_invocations", []))
            for invocation_set in skill.get("invocation_sets", []):
                self.assertIn(invocation_set["tool"], tools)
                referenced.extend(invocation_set["invocations"])
            known = {inv["id"] for tool in tools.values() for inv in tool["invocations"]}
            self.assertTrue(set(referenced).issubset(known))

    def test_amphetamin_mcp_catalog_exposes_only_read_only_group_tools(self):
        registry = yaml.safe_load((ROOT / "registry" / "tools.yaml").read_text(encoding="utf-8"))
        tool = next(item for item in registry["tools"] if item["id"] == "tool.symbiotyc-amphetamin-mcp")
        invocation_ids = {item["id"] for item in tool["invocations"]}
        self.assertEqual(
            invocation_ids,
            {
                "amphetamin.group.health",
                "amphetamin.compute.capabilities",
                "amphetamin.compute.get_job",
            },
        )
        self.assertTrue(all(item["side_effect"] == "read" for item in tool["invocations"]))
        self.assertFalse(any("submit" in item["id"] or "cancel" in item["id"] for item in tool["invocations"]))
        self.assertTrue(any("authenticated" in note.lower() and "not" in note.lower() for note in tool["review_notes"]))

    def test_snapshot_counts_match_asset_inventory(self):
        counts = (ROOT / "registry" / "counts.md").read_text(encoding="utf-8")
        with (ROOT / "registry" / "repositories.csv").open(encoding="utf-8", newline="") as stream:
            repositories = list(csv.DictReader(stream))
        self.assertEqual(len(repositories), 86)
        self.assertEqual(sum(row["owner"] == "SYMBIOTYC" for row in repositories), 20)
        self.assertIn("| `SYMBIOTYC` | 20 |", counts)
        self.assertIn("**Total repository records** | **86**", counts)
        self.assertIn("**Total** | **72**", counts)


    def test_platform_version_registry_preserves_source_and_runtime_version_boundaries(self):
        registry = yaml.safe_load((ROOT / "registry" / "platform-versions.yaml").read_text(encoding="utf-8"))
        self.assertEqual(registry["schema_version"], 1)
        self.assertRegex(registry["snapshot_date"], r"^\d{4}-\d{2}-\d{2}$")
        components = registry["components"]
        self.assertGreaterEqual(len(components), 8)

        ids = [component["component_id"] for component in components]
        self.assertEqual(len(ids), len(set(ids)))
        known_ids = set(ids)
        allowed_runtime_states = {
            "unknown",
            "documented_deployed_unverified",
            "ephemeral_ci_only",
            "not_deployed",
            "not_provisioned",
            "empty_repository",
        }

        for component in components:
            self.assertTrue(component["name"])
            self.assertEqual(component["kind"], "repository")
            source = component["source"]
            self.assertTrue(source["repository"].startswith("SYMBIOTYC/"))
            self.assertTrue(source["default_branch"])
            revision = source.get("commit_sha")
            if revision is not None:
                self.assertRegex(revision, r"^[0-9a-f]{40}$")
            versions = component["versions"]
            for field in ("source_revision", "package_version", "artifact_digest", "deployed_version", "desired_version", "upstream_version"):
                self.assertIn(field, versions)
            self.assertEqual(versions["source_revision"], revision)
            self.assertIn(component["runtime"]["status"], allowed_runtime_states)
            self.assertTrue(component["evidence"])
            for dependency in component.get("dependencies", []):
                self.assertIn(dependency["component_id"], known_ids)
                self.assertTrue(dependency["evidence_ref"])
        self.assertTrue(all(c["versions"]["deployed_version"] is None for c in components))
        worker_registry = next(c for c in components if c["component_id"] == "repo.symbiotyc-group-worker-registry")
        self.assertEqual(worker_registry["source"]["repository"], "SYMBIOTYC/GROUP")
        self.assertEqual(worker_registry["versions"]["source_revision"], "c29705d76cdf89ffcf85b685ffbdddd67f6fac1d")
        self.assertEqual(worker_registry["runtime"]["status"], "not_deployed")
        self.assertIn("symbiotyc.compute.v1", worker_registry["contract_versions"])
        self.assertNotIn("SYMBIOTYC/Worker-Registry", (ROOT / "registry" / "platform-versions.yaml").read_text(encoding="utf-8"))
        provider_snapshots = registry["provider_snapshots"]
        self.assertEqual(len(provider_snapshots), 1)
        cloudflare = provider_snapshots[0]
        self.assertEqual(cloudflare["provider"], "cloudflare")
        self.assertEqual(cloudflare["scope"], "primary_account")
        self.assertEqual(cloudflare["resource_counts"], {"workers": 16, "d1_databases": 8, "kv_namespaces": 6, "queues": 2, "durable_object_namespaces": 1})
        self.assertTrue(cloudflare["snapshot_ref"].endswith("cloudflare-primary-runtime-2026-12-02.json"))
        self.assertEqual(cloudflare["health_status"], "not_checked")
        self.assertTrue(cloudflare["bindings_snapshot_ref"].endswith("cloudflare-primary-bindings-2026-12-02.json"))
        self.assertTrue(cloudflare["d1_catalog_snapshot_ref"].endswith("cloudflare-primary-d1-catalog-2026-12-02.json"))
        self.assertRegex(cloudflare["snapshot_ref"], r"/blob/[0-9a-f]{40}/")
        self.assertRegex(cloudflare["bindings_snapshot_ref"], r"/blob/[0-9a-f]{40}/")
        self.assertRegex(cloudflare["d1_catalog_snapshot_ref"], r"/blob/[0-9a-f]{40}/")
        self.assertEqual(cloudflare["observed_dependency_edges"], 14)
        self.assertEqual(cloudflare["d1_catalog_summary"], {"d1_databases": 8, "sqlite_table_objects": 36, "user_tables_excluding_cf_kv": 28, "migration_records_observed": 3})


if __name__ == "__main__":
    unittest.main()
