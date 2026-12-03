# Platform Version Registry v1

**Snapshot:** 2026-12-02  
**Canonical data:** [registry/platform-versions.yaml](../registry/platform-versions.yaml)  
**Status:** Implemented source-revision baseline; runtime version reconciliation remains partial.

## Purpose

The Platform Version Registry is the machine-readable source for version observations across SYMBIOTYC Cloud components. It complements, rather than replaces:

- `registry/repositories.csv` — repository inventory and visibility;
- the Cloud Wiki `registry/infrastructure.yaml` — provider/resource observations and operational evidence;
- `registry/tools.yaml` — tool and skill discovery/invocation contracts.

The version registry links source repositories to version observations and dependency relationships. It is not a deployment inventory or authorization database.

## Version fields

Each component keeps these fields separate:

| Field | Meaning | Current v1 rule |
|---|---|---|
| `source_revision` | Immutable source commit | GitHub default-branch commit SHA observed at snapshot time |
| `package_version` | Published/package semantic version | Null if no version is declared by a manifest or release |
| `artifact_digest` | Built artifact digest | Null until a build artifact is produced and read back |
| `deployed_version` | Runtime-observed release | Null until an authoritative provider readback identifies it |
| `desired_version` | Policy-selected target | Null until a release plan sets it |
| `upstream_version` | Latest upstream release | Null until upstream provenance is identified |

A Git commit is not a package version. A source commit is not proof that the same revision is deployed. A README deployment statement is documentation evidence, not a fresh runtime probe.

## Runtime status vocabulary

- `unknown` — runtime state was not established in this observation.
- `documented_deployed_unverified` — source documentation reports deployment, but current deployed revision/health was not independently read back.
- `ephemeral_ci_only` — only ephemeral GitHub-hosted CI is evidenced.
- `not_deployed` — repository documentation explicitly says the service/worker is not deployed.
- `not_provisioned` — repository documentation explicitly says the persistent resource is not provisioned.
- `empty_repository` — repository exists but has no source commit.
  
These values must not be collapsed into a generic "active" state. Unknown is not healthy, compatible or deployed.

## Current v1 coverage

The initial snapshot contains 11 repository components across Cloud application source, GROUP compute control plane, compute/CPU/VPS workstreams, Worker Registry, Ecosystem Registry, plugin source repositories, Cloud Wiki and the public CLOUD interface repository.

Important constraints:

- No component has a verified semantic deployed version in this snapshot.
- GROUP's `symbiotyc.compute.v1` is a protocol contract version, not a deployed software version.
- GROUP documentation reports a deployed Worker and D1 binding, but scheduler, dispatcher, Worker agent and production dispatch remain disabled pending acceptance gates.
- CLOUD-CPU and CLOUD-VPS are bootstrap repositories, not proof of persistent worker pools.
- CLOUD is an empty repository at the observation time; no source SHA or package version is invented.
- The Ecosystem Registry component's source SHA is the main-branch revision observed before this registry snapshot was added. Self-registry updates are reconciled on the next observation cycle rather than attempting a self-referential commit hash.

## Update procedure

1. Read the current default-branch commit and record its SHA and timestamp.
2. Read package manifests, lockfiles and release metadata. Record a semantic version only when it is explicitly present.
3. Read the authoritative deployment/provider API for each deployed component. Record deployed revision, release, artifact digest and observation timestamp independently from source.
4. Compare desired and observed state; preserve missing, stale or conflicting values as null/unknown.
5. Resolve dependency references to stable component IDs and attach the source contract or runtime binding that proves each edge.
6. Update the YAML through a reviewable PR and run the complete registry validation workflow.
7. Publish the corresponding Cloud Wiki operations/evidence update. Do not enable rollout or dispatch as a side effect of registry maintenance.

## Next implementation phase

- Extend coverage from repository source revisions to live Cloudflare Workers, D1, KV, Queues, Durable Objects and service bindings.
- Add Vercel project/deployment observations where they are part of the Cloud platform.
- Capture package versions, release tags, artifact digests and runtime-observed versions.
- Add compatibility records and release manifests with canary/rollback evidence.
- Generate the Version Operations Console from the canonical YAML and live provider observations.
- Add scheduled reconciliation only after rate limits, stale-state handling, idempotency and audit are covered by tests.

This v1 is a source-backed foundation, not a claim that the entire cloud platform is already under live version control.

## Provider runtime snapshot

The canonical version registry now links an immutable, read-only snapshot of the primary Cloudflare account: 16 Workers, 8 D1 databases, 6 KV namespaces, 2 Queues and 1 Durable Object namespace. The snapshot records each Worker’s latest Cloudflare version number/ID, deployment ID, deployment timestamp, traffic allocation, compatibility date, script tag and etag.

The snapshot is pinned to a Wiki commit rather than a mutable branch. It deliberately omits account IDs, tokens and deployment-author identity fields.

**Interpretation constraints:**
- Cloudflare Worker version numbers are sequential provider versions, not semantic application releases.
- A 100% deployment allocation is not a health check.
- Runtime health and source-commit-to-deployment alignment remain unverified.
- D1 list metadata reports zero tables for all eight databases, while the prior direct SQL audit recorded ten tables for `symbiotyc-control-state`; the discrepancy remains open.
- Only the primary Cloudflare account was read. The secondary profile was not accessed.

The next reconciliation stage must bind each deployed Worker version to a source commit or immutable build artifact, then add independent health and E2E evidence. The provider snapshot is a dated observation, not an authorization source or a deployment command.

## Binding and database catalog evidence

The primary Cloudflare snapshot is now linked to two additional immutable observations:

- **Worker binding graph:** 16 Worker settings inspected, 14 configured dependency edges across service, D1, KV, Durable Object and rate-limit bindings. The snapshot stores only binding names/types and resource identifiers; secret values are excluded.
- **D1 schema catalog:** all eight D1 databases inspected through read-only SQLite catalog queries. The snapshot records 36 SQLite table objects, 28 user tables after excluding `_cf_KV`, and three migration records for `symbiotyc-group-compute-state`.

These are configuration/schema observations, not application-level E2E verification. Unmapped resources remain unresolved rather than assumed unused. The D1 provider list's `num_tables: 0` is not treated as authoritative after direct SQL catalog readback.

