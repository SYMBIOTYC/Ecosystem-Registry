# Snapshot counts — 2026-12-03

## GitHub repository inventory
| Owner | Repositories visible |
|---|---:|
| `SYMBIOTYC` | 20 |
| `SpineAnimator` | 18 |
| `vladleopold` | 44 |
| `ukraine-devs` | 2 |
| `awesome-selfhosted` | 2 |
| **Total repository records** | **86** |

The SYMBIOTYC owner-scope count was reconciled against the authorized GitHub listing on 2026-12-03; `SYMBIOTYC/company-history` was added after its omission from the prior 2026-12-02 snapshot. The previous snapshot recorded 19 SYMBIOTYC repositories; the current listing and registry contain 20. `SYMBIOTYC/GROUP` was added in the preceding reconciliation. The two `awesome-selfhosted` repositories are external partner catalog sources, not SYMBIOTYC-owned repositories. These are repository metadata records, not distinct products or production services. The vladleopold inventory is owner-scoped and is not automatically attributed to SYMBIOTYC. Private repositories are included only as metadata; no private source is reproduced.

## Asset records by type
| Type | Count |
|---|---:|
| Project | 10 |
| Product | 9 |
| Website | 5 |
| Tool | 11 |
| Infrastructure | 4 |
| Organization | 3 |
| Person / Team | 3 |
| Application | 6 |
| Interface | 2 |
| Technology | 11 |
| Service | 5 |
| Integration | 3 |
| **Total** | **72** |

## Important distinctions
- Repository count: 86.
- Asset-record count: 72.
- Confirmed production service count: **0 verified in this snapshot**.
- Five Service records describe development/local or workflow components; none is independently verified as a production service.
- Six external Tool records are upstream catalog candidates only. One first-party GROUP Tool is partially deployed: three read-only invocations are configured, while approval endpoints are source-only and the authenticated MCP round-trip is not yet verified.
- The partner catalog is discovery-only. Catalog membership does not authorize installation, network access, credentials, or invocation.
- Product count is a separate classification and should not be inferred from the repository count.
- A configured homepage or successful CI workflow is not proof of a live production service.

## Cloudflare provider-resource inventory — 2026-12-09

| Resource family | Primary profile | Secondary profile | Total |
|---|---:|---:|---:|
| Worker scripts | 23 | 13 | **36** |
| D1 databases | 10 | 0 | **10** |
| Workers KV namespaces | 9 | 8 | **17** |
| Queues | 4 | 0 | **4** |
| Durable Object namespaces | 2 | 0 | **2** |
| **Provider resource records** | **48** | **21** | **69** |

These are read-only provider records across two separately scoped linked Cloudflare profiles. They are not additional product/asset records or repository records, and the secondary profile is not automatically attributed to SYMBIOTYC. All 36 Worker scripts returned deployment records, but 100% traffic allocation is not a health or end-to-end check. The four primary-profile Queues report zero producers; event delivery is not established. R2 is not enabled in either profile. Detailed provider evidence is kept in the access-controlled Cloud Wiki; no account IDs, resource UUIDs, secrets or private endpoints are copied here.