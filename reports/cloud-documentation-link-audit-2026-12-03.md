# Cloud Documentation-Link Audit — 2026-12-03

**Status:** PARTIAL / NOT COMPLIANT  
**Scope:** Connected GitHub owner listings for `SYMBIOTYC`, `SpineAnimator`, `vladleopold`, and `ukraine-devs`; canonical inventory `registry/repositories.csv`.  
**Audit mode:** Read-only inspection plus this report-only change. No source code, deployment, production configuration, credentials, or existing README files were changed.

## 1. Repository census

The connected GitHub listing returned 20 repositories under `SYMBIOTYC`, 18 under `SpineAnimator`, 44 under `vladleopold`, and 1 under `ukraine-devs` (83 owner-scoped repository listings total in the returned first pages).

Interpretation:
- `SYMBIOTYC` and `SpineAnimator` are owner scopes represented as first-party ecosystem groups in the registry. Actual legal/IP ownership is not inferred from this grouping.
- `vladleopold` repositories remain personal-owner candidates unless a documented parent/child or service relationship independently establishes ecosystem scope. The registry itself marks these as unverified personal-owner inventory.
- The `ukraine-devs` owner listing returned `GracePlan`; the registry also records `ukraine-devs/Wiki`, but that repository was not present in the returned owner listing. Its existence was independently visible through a public contents endpoint; it is not counted as an owner-list match.
- The registry separately records two `awesome-selfhosted` partner repositories. They are external sources, not first-party assets.
- The 44 personal-owner repositories are not automatically promoted to confirmed first-party assets by this audit.
- No archived repositories appeared in the four returned owner listings. This statement is limited to those returned pages and is not a claim about repositories beyond listing coverage.

## 2. Registry source and drift

Canonical inventory path: `registry/repositories.csv` in `SYMBIOTYC/Ecosystem-Registry`. The root-level path `repositories.csv` does not exist; the canonical file is under `registry/`.

Observed inventory metadata:
- Repository inventory blob: `fc330ba44b5ec1ed45c2ef447e90e50691e0ec1f`.
- Registry README snapshot says 85 repository metadata records and 72 asset records, dated 2026-12-02.
- Registry rows include lifecycle values such as `UNVERIFIED` and `DEVELOPMENT`; inventory presence is not treated as proof of deployment, activity, or ownership.

## 3. Verified documentation destinations

- Public API Wiki repository: https://github.com/SYMBIOTYC/CLOUD
- Public Site target: https://symbiotyc.github.io/CLOUD/ — link target is specified in policy; live publication remains **NOT VERIFIED** by this audit.
- Private Cloud Wiki repository: https://github.com/SYMBIOTYC/SYMBIOTYC-CLOUD-WIKI — API contents access succeeded for the connected identity. Public READMEs must not receive private Wiki links.
- Verified private sector index: `Architecture/Compute-Infrastructure/README.md` in the private Cloud Wiki. Its path is confirmed by the private Wiki root README. This path is access-controlled and must only be linked from authorized private documentation.
- The private Wiki root README is present (blob `40b5e4286e8ed2ff2b970b2c8f1b596786f1faff`). Private deep paths are intentionally not copied into public inventory fields or public README changes.

## 4. README checks completed

The following root READMEs were fetched from their default branches and checked for the exact required section heading, Public API Wiki URL, Public Site URL, and presence of a visibility-appropriate sector Wiki link.

| Repository | README blob SHA | Exact section | Public API Wiki | Public Site | Sector Wiki |
|---|---|---:|---:|---:|---|
| `SYMBIOTYC/SYMBIOTYC-CLOUD` | `2077b8a915297885034b1594adaf70a15a95a2e9` | yes | yes | yes | private Wiki link present; component-specific target requires further validation |
| `SYMBIOTYC/CLOUD` | `f867979eb88d7adce3caa2537ee2740da6ea948f` | yes | yes | yes | not found in checked README text |
| `SYMBIOTYC/CLOUD-COMPUTE` | `fd14346cee4ad9276dd090cec168d452951d52b6` | yes | yes | yes | not found in checked README text |
| `SYMBIOTYC/CLOUD-CPU` | `651b71fc5631d2ce44e41015c66dd5ffbe775896` | yes | yes | yes | not found in checked README text |
| `SYMBIOTYC/CLOUD-VPS` | `68572161dafce70384b906ba59cfdfa6004362c2` | yes | yes | yes | not found in checked README text |
| `SYMBIOTYC/Worker-Registry` | `613fe3520eee5e4e2808c4419d25480d2c732d95` | yes | yes | yes | not found in checked README text |
| `SYMBIOTYC/GROUP` | `65e0e2d9627d876aef62dae614bf45aef0ef2c79` | yes | yes | yes | not found in checked README text |
| `SYMBIOTYC/PLUGINS` | `ab64f49661f9f9cef6ce322888b7d67cd8950ec1` | yes | yes | yes | not found in checked README text |
| `SYMBIOTYC/SYMBIOTYC-PLUGINS` | `661f73657cc75a590cdf524e69480ff14edc2a54` | yes | yes | yes | private Wiki link present; component-specific target requires further validation |
| `SYMBIOTYC/Ecosystem-Registry` | `b07aa418241ce3fbf765cc814c0a3090d8046a87` | no | no | no | not applicable until central README is brought under the contract |

These are the only ten root READMEs whose content was directly audited in this run. No compliance claim is made for the other repositories or independently maintained nested README files. The current evidence does not justify bulk automatic README edits: sector mapping, visibility and component relationships must be established per repository first.

## 5. Submodule/service README coverage

Not completed. Parent README references and repository trees still need a systematic pass to identify independently maintained submodule, service, tool, and plugin READMEs. No inferred submodule path is recorded as verified.

## 6. PR and CI evidence

- Existing open PR search in `SYMBIOTYC/Ecosystem-Registry` for documentation work returned no matches.
- This PR changes only this audit report. No CI run or required-check result is asserted here.
- No README compliance fixes are included because the required component-specific sector mappings are not yet verified for the checked public repositories.
- No PR was merged and no direct write to `main` was made.

## 7. Unresolved work

1. Complete pagination/reconciliation and verify repository metadata (visibility, default branch, archived state) for every owner listing; distinguish inaccessible/private resources from genuinely missing paths.
2. Resolve each registry row against the live owner listings, including the unlisted `ukraine-devs/Wiki` record and all personal-owner candidates.
3. Fetch every confirmed in-scope root README and every independently maintained README linked by a parent README.
4. Assign verified component-specific sector Wiki destinations, with public/private-safe link sets. Keep an explicit `UNMAPPED` state where no authoritative mapping exists.
5. Re-audit README links, anchors and access boundaries, then submit deterministic per-repository README-only PRs. Do not mark a repository compliant until its complete root and nested README set passes.

**Conclusion:** This report records a partial, evidence-bounded baseline. Overall ecosystem documentation-link compliance remains **NOT VERIFIED**.
