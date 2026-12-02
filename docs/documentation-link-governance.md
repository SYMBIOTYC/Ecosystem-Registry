# SYMBIOTYC Cloud Documentation Link Governance

**Policy ID:** `SYMBIOTYC-DOC-LINKS-v1`  
**Status:** Proposed baseline; rollout requires repository-by-repository verification.  
**Owner:** SYMBIOTYC Cloud platform governance.

## 1. Purpose

Every active repository and every independently maintained submodule, service, tool, or plugin in the SYMBIOTYC Cloud ecosystem must provide a predictable documentation entry point from its root `README.md`. The README is a navigation contract, not a duplicate of the canonical architecture.

## 2. Canonical destinations

| Destination | Canonical URL | Authority |
|---|---|---|
| Private Cloud Wiki | Access-controlled destination; resolve from the private registry and include only in authorized private READMEs unless public disclosure is explicitly approved | Private platform architecture, operational procedures, internal sector trees |
| Public API Wiki source | https://github.com/SYMBIOTYC/CLOUD | Public-safe API, agent, component and TechMap catalogs |
| Public Site | https://symbiotyc.github.io/CLOUD/ | Intended GitHub Pages URL; live publication is NOT VERIFIED. The public API Wiki README states that Pages source must be set to GitHub Actions before deployment can publish. |
| Cloud implementation | https://github.com/SYMBIOTYC/SYMBIOTYC-CLOUD | Private platform implementation |
| Ecosystem Registry | https://github.com/SYMBIOTYC/Ecosystem-Registry | Repository/component inventory and relationship metadata |

Known sector entry points must be linked by the component README when relevant. Example: Compute Infrastructure index:
https://github.com/SYMBIOTYC/SYMBIOTYC-CLOUD-WIKI/blob/main/Architecture/Compute-Infrastructure/README.md

Do not fabricate sector paths, branch names, anchors, API endpoints, or deployment URLs. Resolve them from the canonical Wiki tree, source repository, or registry and record verification evidence.

## 3. Required README contract

Every in-scope repository root README must contain a section titled exactly:

`## SYMBIOTYC Cloud — Documentation & Integration`

That section must include:
- Private Cloud Wiki landing page (access-controlled).
- Public API Wiki source.
- Public Site link with the exact visible label `Public Site`.
- The component's relevant sector Wiki index or canonical directory.
- Related repositories/services and the component's role.
- Documentation ownership: platform architecture, public API contract, component implementation, ecosystem relationships.

For a standalone submodule/service/tool with its own README, add the same section in a scoped form. It may point to the parent repository's README as well as its own sector page.

## 4. Visibility and confidentiality rules

- **Private repositories:** may link to private Wiki sections, branch trees, and directories that the reader is authorized to access, plus the public API Wiki and Public Site.
- **Public repositories:** default to public sector pages, the public API Wiki, and the Public Site target. Do not include the private Wiki URL unless the organization explicitly approves disclosure of the private repository's existence. Never expose private deep paths, internal branch names, unpublished API routes, secrets, customer data, private logs, or private artifact locations in public README files.
- **Private documentation is never made public to satisfy link completeness.** A 401/403 for an unauthorized reader is an access boundary, not a broken link.
- Public and private link sets must be generated from visibility-aware metadata, not copied blindly between repositories.

## 5. Copy-ready README template

```markdown
## SYMBIOTYC Cloud — Documentation & Integration

### Canonical Documentation
- [Private Cloud Wiki (access-controlled)](https://github.com/SYMBIOTYC/SYMBIOTYC-CLOUD-WIKI)
- [Public API Wiki](https://github.com/SYMBIOTYC/CLOUD)
- [Public Site](https://symbiotyc.github.io/CLOUD/)

### Component Documentation
- Sector: <verified sector name>
- Sector Wiki: <verified canonical URL>
- Component directory: <verified repository path or Wiki directory>
- Related services: <verified repository/service links>

### Ownership
- Platform architecture: SYMBIOTYC-CLOUD-WIKI
- Public API contracts and catalogs: SYMBIOTYC/CLOUD
- Component implementation: this repository
- Cross-project inventory and relationships: SYMBIOTYC/Ecosystem-Registry
```

Replace every angle-bracket placeholder with a verified value before merging. Remove inapplicable component-directory entries only when the component is not independently maintained.

## 6. Registry metadata

Each repository record should ultimately carry:
- canonical repository URL and default branch;
- visibility and lifecycle state (active, deprecated, archived, candidate);
- ecosystem owner/group and component type;
- root README path and independently maintained submodule README paths;
- canonical Wiki sector URL(s);
- public API Wiki URL and Public Site URL;
- private documentation reference (where applicable);
- last verification timestamp and evidence source.

A repository's presence in an inventory is not proof that it is active, owned, deployed, or in scope. Resolve candidate and external records before enforcement.

## 7. Automated enforcement

Implement a visibility-aware Documentation Link Auditor with these gates:

1. Discover repositories from the Ecosystem Registry and installed GitHub organization inventory.
2. Reconcile repository metadata with actual GitHub owner, visibility, default branch, archived state, and README path.
3. Parse root README and registered submodule README files.
4. Require the exact section title and canonical destination labels.
5. Validate public URLs and anchors without treating auth-gated private pages as broken.
6. Validate private Wiki links using an authorized GitHub API identity; distinguish 401, 403, 404, rate-limit, and transport errors.
7. Verify sector links resolve to a known file/directory in the canonical Wiki tree.
8. Emit machine-readable JSON plus a Markdown compliance report with repository, path, missing requirement, visibility, verification timestamp, and evidence.
9. Run on pull requests and on a scheduled cadence. New or changed repositories must be reconciled before they are marked compliant.
10. Use least-privilege read permissions. Never copy tokens into logs or repository files.

Suggested states: `COMPLIANT`, `MISSING_SECTION`, `MISSING_PUBLIC_API_WIKI`, `MISSING_PUBLIC_SITE`, `MISSING_SECTOR_LINK`, `PRIVATE_LINK_UNVERIFIED`, `BROKEN_PUBLIC_LINK`, `REGISTRY_DRIFT`, `OUT_OF_SCOPE`.

A validator must not auto-rewrite README files until the repository's sector mapping and visibility policy are verified. Safe automatic fixes may be proposed as branches/PRs after deterministic mapping exists.

## 8. Rollout and acceptance

- F0 — inventory: reconcile all registry records, organization repositories, external candidates, archived/deprecated assets, and independently maintained submodules.
- F1 — mapping: assign each in-scope component its canonical sector Wiki destination and visibility-safe link set.
- F2 — pilot: apply the contract to Cloud control-plane and compute repositories; verify links and review diffs.
- F3 — rollout: update all remaining in-scope root and submodule READMEs through reviewable changes.
- F4 — enforcement: enable required CI checks after the pilot has a stable, tested validator.
- F5 — continuous audit: publish dated compliance reports and detect registry/link drift.

Definition of Done:
- 100% of confirmed in-scope active repositories have compliant root README navigation.
- 100% of independently maintained in-scope submodules/services/tools have scoped documentation links.
- All public links and anchors resolve.
- Private links are checked with authorized identity; unauthorized access is not misreported as 404.
- Every component has a verified sector mapping or an explicit `UNMAPPED` exception with an owner and remediation record.
- New repositories cannot be marked compliant until their documentation mapping is present.
- No secrets or private operational content are exposed in public README files.

## 9. Current known limitation

The current Ecosystem Registry snapshot contains 85 repository metadata records and 72 asset records (2026-12-02). This is a scoped inventory, not yet proof of complete organization-wide coverage. The policy is therefore a governance baseline; full compliance must not be claimed until F0–F5 evidence is published.
