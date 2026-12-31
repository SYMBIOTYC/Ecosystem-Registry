# SYMBIOTYC Ecosystem Registry

Canonical inventory for the SYMBIOTYC technology ecosystem and explicitly related projects.

**Snapshot:** 2026-12-03  
**Asset records:** 72  
**Repository metadata records:** 86

## Start here
- [GitHub repository and runner inventory](docs/github-repositories-inventory.md) — dated list of 82 accessible repositories with direct links, short descriptions and runner capabilities.
- [Documentation Link Governance](docs/documentation-link-governance.md) — mandatory README navigation contract, public/private link boundaries, sector mapping, CI audit design and rollout acceptance criteria.
- [Platform Version Registry](registry/platform-versions.yaml) — evidence-backed source revisions, explicit unknown deployed/desired versions, and dependency references for the first Cloud platform component set.
- [Platform Version Registry operations](docs/platform-version-registry.md) — field semantics, runtime evidence rules, update procedure and v1 limitations.

- [Asset records](registry/records.csv)
- [Repository inventory](registry/repositories.csv)
- [Canonical Tool and Skill Registry](registry/tools.yaml)
- [awesome-selfhosted catalog sync](docs/awesome-selfhosted-sync.md)
- [Taxonomy and counting rules](registry/taxonomy.md)
- [Review queue](registry/review-queue.md)
- [Snapshot counts](registry/counts.md) — repository, asset and separately scoped provider-resource snapshots.

## Scope
Tracks organizations, products, projects, services, websites, tools, technologies, infrastructure, integrations, applications, interfaces, and people/teams. The Tool Registry keeps external catalog candidates separate from the first-party GROUP control-plane tool, its deployed read-only invocations, and source-only approval endpoints.

## Evidence and safety
Repository existence is not equivalent to a working product or deployed service. Public/private visibility is recorded. Private source code, credentials, user data, HAR captures and licensed assets must not be copied into this registry. External catalog data is imported read-only at an immutable revision and carries attribution/license provenance.

## Ownership boundaries
The SpineAnimator SA-Wiki documents the owner-declared operating model that SYMBIOTYC owns the 2Spine / SA product domain for platform and engineering governance. This does not change GitHub repository ownership and is not a legal/IP title determination.

## Snapshot caveat
All numbers are scoped and date-stamped. The two awesome-selfhosted repositories are external partner sources, not SYMBIOTYC-owned assets. Six external self-hosted software records remain catalog candidates. The first-party GROUP control-plane tool has three read-only invocations configured through AMPHETAMIN, but remains deployed_unverified until an authenticated external MCP round-trip passes; its approval endpoints are source-only and not active.

## SYMBIOTYC Cloud — Documentation & Integration

### Canonical Documentation
- [Public API Wiki](https://github.com/SYMBIOTYC/CLOUD)
- [Public Site](https://symbiotyc.github.io/CLOUD/)

### Component Documentation
- [Public component catalog](https://github.com/SYMBIOTYC/CLOUD/blob/main/docs/component-catalog.md)
- [Documentation link governance](docs/documentation-link-governance.md)
- [Repository-specific mapping ledger](registry/documentation-mappings.csv)

### Ownership
- Public API contracts and catalogs: [SYMBIOTYC/CLOUD](https://github.com/SYMBIOTYC/CLOUD)
- Repository and component inventory: this repository
- Private platform architecture: maintained in the access-controlled Cloud Wiki; no private deep paths are published here.
