#!/usr/bin/env python3
"""Visibility-aware, local compliance gate for the public ecosystem registry.

This first-stage gate validates the registry's mapping ledger and this repository's
public README. It does not fetch private repositories or claim remote README
compliance; those checks require an authorized cross-repository audit identity.
"""
from __future__ import annotations

import argparse
import csv
import io
import subprocess
import sys
from pathlib import Path

FIRST_PARTY_OWNERS = {"SYMBIOTYC", "SpineAnimator"}
PUBLIC_SECTOR_PREFIX = "https://github.com/SYMBIOTYC/CLOUD/blob/main/docs/"
REQUIRED_HEADING = "## SYMBIOTYC Cloud — Documentation & Integration"
REQUIRED_LINKS = (
    "https://github.com/SYMBIOTYC/CLOUD",
    "https://symbiotyc.github.io/CLOUD/",
)
MAPPING_FIELDS = {
    "repository", "visibility", "mapping_status", "sector_wiki_url", "evidence"
}


def read_rows(path: Path) -> list[dict[str, str]]:
    with path.open(encoding="utf-8", newline="") as stream:
        return list(csv.DictReader(stream))


def read_text_rows(value: str) -> list[dict[str, str]]:
    return list(csv.DictReader(io.StringIO(value)))


def validate_inventory(
    inventory_path: Path,
    mappings_path: Path,
    readme_path: Path,
    *,
    base_inventory_text: str | None = None,
) -> list[str]:
    errors: list[str] = []
    inventory = read_rows(inventory_path)
    mappings = read_rows(mappings_path)
    inventory_by_repo: dict[str, dict[str, str]] = {}

    for row in inventory:
        repo = row.get("repository", "")
        if row.get("owner") not in FIRST_PARTY_OWNERS:
            continue
        if not repo:
            errors.append("first-party inventory row has an empty repository")
            continue
        if repo in inventory_by_repo:
            errors.append(f"duplicate first-party inventory repository: {repo}")
        inventory_by_repo[repo] = row

    mapping_by_repo: dict[str, dict[str, str]] = {}
    for row in mappings:
        repo = row.get("repository", "")
        if not repo:
            errors.append("documentation mapping has an empty repository")
            continue
        if repo in mapping_by_repo:
            errors.append(f"duplicate documentation mapping: {repo}")
        mapping_by_repo[repo] = row
        if not MAPPING_FIELDS.issubset(row):
            errors.append(f"mapping schema incomplete for {repo}")

    for repo, row in inventory_by_repo.items():
        mapping = mapping_by_repo.get(repo)
        if mapping is None:
            errors.append(f"missing documentation mapping: {repo}")
            continue
        if mapping.get("visibility") != row.get("visibility"):
            errors.append(f"visibility mismatch for {repo}")
        status = mapping.get("mapping_status", "")
        url = mapping.get("sector_wiki_url", "").strip()
        evidence = mapping.get("evidence", "").strip()
        if status not in {"VERIFIED", "UNMAPPED"}:
            errors.append(f"invalid mapping_status for {repo}: {status}")
        if status == "VERIFIED":
            if not url.startswith(PUBLIC_SECTOR_PREFIX):
                errors.append(f"verified mapping must use a public sector Wiki document: {repo}")
            if not evidence:
                errors.append(f"verified mapping requires evidence: {repo}")
        elif url:
            errors.append(f"UNMAPPED entry must not carry a sector URL: {repo}")

    for repo in set(mapping_by_repo) - set(inventory_by_repo):
        errors.append(f"orphan documentation mapping: {repo}")

    try:
        readme = readme_path.read_text(encoding="utf-8")
    except OSError as exc:
        errors.append(f"cannot read central README: {type(exc).__name__}")
        readme = ""
    if REQUIRED_HEADING not in readme:
        errors.append("central README missing required Cloud documentation heading")
    for url in REQUIRED_LINKS:
        if url not in readme:
            errors.append(f"central README missing canonical public link: {url}")
    if "SYMBIOTYC-CLOUD-WIKI" in readme:
        errors.append("public central README must not expose private Cloud Wiki paths")

    if base_inventory_text is not None:
        previous = {
            row.get("repository", "")
            for row in read_text_rows(base_inventory_text)
            if row.get("owner") in FIRST_PARTY_OWNERS
        }
        for repo in set(inventory_by_repo) - previous:
            mapping = mapping_by_repo.get(repo, {})
            if mapping.get("mapping_status") != "VERIFIED" or not mapping.get("sector_wiki_url", "").strip():
                errors.append(f"new repository requires VERIFIED sector mapping: {repo}")

    return errors


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--base-ref", help="Git ref containing the pre-change registry/repositories.csv")
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1])
    args = parser.parse_args()
    root = args.root
    base_text = None
    if args.base_ref:
        try:
            base_text = subprocess.run(
                ["git", "show", f"{args.base_ref}:registry/repositories.csv"],
                check=True, capture_output=True, text=True, encoding="utf-8",
            ).stdout
        except (subprocess.CalledProcessError, OSError):
            print("ERROR: cannot read base registry snapshot for new-repository gating", file=sys.stderr)
            return 2

    errors = validate_inventory(
        root / "registry" / "repositories.csv",
        root / "registry" / "documentation-mappings.csv",
        root / "README.md",
        base_inventory_text=base_text,
    )
    if errors:
        for error in errors:
            print(f"ERROR: {error}")
        return 1
    print("Cloud documentation registry gate: PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
