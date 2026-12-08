# Cloud Documentation-Link Audit — public-safe reconciliation update (2026-12-03)

**Status:** PARTIAL / NOT COMPLIANT. This is the current public summary. It does not claim that every repository or README is compliant.
**Evidence:** authenticated GitHub owner listings, direct repository metadata reads, root README fetches, recursive Git Trees, authorized private content reads, and committed GitHub PR heads.
**Privacy:** private Wiki deep paths, private subcomponent paths, private blob identifiers and internal artifacts are intentionally omitted from this public report. Exact private evidence remains accessible only inside the relevant private repositories.

## 1. Corrected repository census

The four owner-list calls returned 83 repositories:
- SYMBIOTYC: 20
- SpineAnimator: 18
- vladleopold: 44
- ukraine-devs: 1

A direct repository-metadata read additionally confirmed `ukraine-devs/Wiki`: public, default branch `main`, not archived, but repository size 0 and an empty Git tree. It was omitted from the owner-list result. The known owner-scope total is therefore 84.

The previous registry had 85 rows and omitted `SYMBIOTYC/company-history`, which is present in the SYMBIOTYC owner listing. This reconciliation adds it. The corrected inventory contains 86 repository metadata records: 84 owner-scope records plus two external awesome-selfhosted partner sources.

| Owner / group | Records | Classification |
|---|---:|---|
| SYMBIOTYC | 20 | Organization owner scope |
| SpineAnimator | 18 | Organization owner scope |
| vladleopold | 44 | Personal-owner candidates; not automatically attributed to SYMBIOTYC |
| ukraine-devs | 2 | Related owner scope; one repository is empty |
| awesome-selfhosted | 2 | External partner sources |
| **Total** | **86** | **84 owner-scope + 2 external** |

Lifecycle distinctions now recorded in the inventory:
- `SpineAnimator/CYBORG`: empty repository.
- `ukraine-devs/Wiki`: empty public repository, confirmed by direct metadata/tree lookup.
- `SpineAnimator/spine-scripts`: deprecated historical JSX archive, not an active tool.
- No archived repository was returned in the 83 owner-list results; the additional empty Wiki repository also reports `archived=false`.
- The 44 vladleopold repositories remain personal-owner candidates unless a separately documented relationship proves ecosystem scope.

## 2. Root README coverage

The confirmed organization owner scope contains 38 repositories (20 SYMBIOTYC and 18 SpineAnimator). All 38 root README locations were checked:
- 36 root README files were fetched successfully.
- `SYMBIOTYC/CY-cyborg_model`: root README not found (404).
- `SpineAnimator/CYBORG`: GitHub reports an empty repository.
- At the initial baseline, 10 of the 36 fetched READMEs contained the exact required heading plus the Public API Wiki and Public Site links; 26 did not satisfy that baseline.
- Root README-only remediation PRs are now open for confirmed assets where deterministic navigation can be added. An explicit `UNMAPPED` record is used where no public-safe component-specific Wiki page was verified.

Repository-level readme blob evidence is retained in the authorized GitHub history and the PR commits. Private blob IDs and private deep paths are not copied into this public report.

## 3. Nested README audit

Recursive Git Trees and parent README references were compared. The audit distinguishes a README that is explicitly linked by its parent from unrelated vendored, fixture, generated or archive README files.

- The private plugin repository's parent README explicitly records 15 independently maintained plugin-package READMEs plus a catalog README. All 16 were fetched. Ten package READMEs already contained the required Cloud navigation section at the baseline; five received individual README-only remediation PRs. The catalog README has its own separate PR.
- Three private Cloud Wiki navigation-index READMEs linked by the Wiki landing README were fetched. They are architecture/knowledge indexes, not standalone services or tools; their internal paths are withheld here.
- The private Spine Animator core README records a generator-service README. Both the root README and the independently maintained service README have separate README-only PRs.
- The public PLUGINS repository contains an AMPHETAMIN service README; a separate public-safe README-only PR adds the Cloud section.
- The CY CLI source README references a macOS bridge README in the release repository. The redirected release repository was resolved to `SYMBIOTYC/CY_CLI`; separate PRs cover its root README and the referenced bridge README.
- Recursive-tree READMEs not linked or recorded by a parent README (for example vendor, test-fixture, archive-internal and generated documentation files) were not reclassified as standalone in-scope components.

Private package names and exact nested paths are deliberately withheld from this public report. They are available to authorized reviewers in the relevant private GitHub repository and PR changed-file lists.

## 4. Verified mappings and exceptions

The machine-readable mapping ledger contains 38 first-party organization rows:
- Seven entries have verified public destinations in the Cloud Public Component Catalog.
- Thirty-one entries remain explicitly `UNMAPPED`; they require a verified component-specific sector page before compliance can be claimed.

Additional sector evidence was verified in authorized private documentation for Compute Infrastructure, the Symbiotyc Compute Protocol, Kilo AI Gateway, plugin workflow architecture, SA PSD/runtime integration and Spine-Link execution. Private Wiki page paths are intentionally not reproduced here and are not inserted into public README files.

The following component-specific mappings remain unresolved:
- CY / coding-agent toolchain and gateway.
- Company-history / organization sector.
- Autopilot and Pipette plugin-specific pages.
- SA public frontend, resize and public runner components where the only detailed sector pages are access-controlled.
- Several wrapper, archive and tool components without a dedicated authoritative sector page.

An `UNMAPPED` entry is an exception with an owner/remediation requirement, not a passing compliance result.

## 5. Machine compliance gate

Central PR #16 is merged:
- PR: https://github.com/SYMBIOTYC/Ecosystem-Registry/pull/16
- Merge commit: `5933fea0ab351c5c2be2b4fe90403321909016bc`
- `catalog-sync-tests` run: `47138229634`, conclusion `success`.

The gate validates the mapping ledger, duplicate/missing mappings, visibility parity, safe public sector URLs, the central registry README contract, and requires a VERIFIED mapping for newly added first-party registry rows. It does **not** yet recursively fetch remote README files from every other repository; private repository verification remains an authorized audit operation.

Central audit PR #15 is merged:
- PR: https://github.com/SYMBIOTYC/Ecosystem-Registry/pull/15
- Merge commit: `73c6c6e9338311b383626da3f769c110004c6224`.

## 6. README-only remediation PRs

The following PRs were opened as separate review units. They remain reviewable and are not automatically merged.

### Cloud platform and plugin packages
- [CLOUD-COMPUTE #7](https://github.com/SYMBIOTYC/CLOUD-COMPUTE/pull/7) — `39c1cd5a73c90ab434ffa78f2791863222bbddd3`.
- [CLOUD-CPU #7](https://github.com/SYMBIOTYC/CLOUD-CPU/pull/7) — `dbea1a541e7e4b42ba43585fd66ef4da146583a6`.
- [CLOUD-VPS #7](https://github.com/SYMBIOTYC/CLOUD-VPS/pull/7) — `25471af48d7b6312a8e3abb27af06977308255f6`.
- [GROUP #32](https://github.com/SYMBIOTYC/GROUP/pull/32) — `cb7dd3f50e5796bd06593f3757e0fa7de7dbc414`.
- [PLUGINS #38](https://github.com/SYMBIOTYC/PLUGINS/pull/38) — `e5fd88d75990aaecfcf5e8ae52a018b9bd94df31`.
- [Public AMPHETAMIN README #39](https://github.com/SYMBIOTYC/PLUGINS/pull/39) — `ea67cfb81b78709c09bfc0157e00f61c7eaa8460`.

### Private plugin package documentation
- [Private plugin PR #64 — AMPHETAMIN](https://github.com/SYMBIOTYC/SYMBIOTYC-PLUGINS/pull/64) — `b35e4b508aad72afad7b575c1a5fb16b5729d199`.
- [Private plugin PR #65 — catalog index](https://github.com/SYMBIOTYC/SYMBIOTYC-PLUGINS/pull/65) — `6308748e226ead8a768af45267b5af1c45f13174`.
- [Private plugin PR #66 — Spine-Link](https://github.com/SYMBIOTYC/SYMBIOTYC-PLUGINS/pull/66) — `d24b35f75baa8e3ac9d3988d7298524d77f67b00`.
- [Private plugin PR #67 — Kilo Free](https://github.com/SYMBIOTYC/SYMBIOTYC-PLUGINS/pull/67) — `8d3d3ae3c12446d13bfdd088e5b4c6d000808f9f`.
- [Private plugin PR #68 — Autopilot](https://github.com/SYMBIOTYC/SYMBIOTYC-PLUGINS/pull/68) — `93c11785a8ce699cc450c3ade9666a92690d078a`.
- [Private plugin PR #69 — Pipette](https://github.com/SYMBIOTYC/SYMBIOTYC-PLUGINS/pull/69) — `7776a05052d4d989d800b19f4085bff94bdce9ec`.

### SpineAnimator and CY documentation
- [Private Spine core root README #183](https://github.com/SpineAnimator/spine-animator-private/pull/183) — `b0dd17ddc67616b3b7004fef94af73a879364ab3`.
- [Private Spine generator README #184](https://github.com/SpineAnimator/spine-animator-private/pull/184) — `19cdc2e63ad4c16e5b8341e1accdf71d3aba45fc`.
- [SA-Wiki root README #37](https://github.com/SpineAnimator/SA-wiki/pull/37) — `78f6412a253963f55f976cf05d99b4505fb39fd6`.
- [Spine web source README #35](https://github.com/SpineAnimator/spine-web-source/pull/35) — `4c486a9e1d39b7f2630209054991edf1f5a3967e`.
- [Spine Pages README #45](https://github.com/SpineAnimator/SpineAnimator.github.io/pull/45) — `b9ea2f41166671fd919c57c7de01e4b8e2e28104`.
- [Spine-Resize README #22](https://github.com/SpineAnimator/Spine-Resize/pull/22) — `0a6ca8c5314b50e66ddff4de7e1a4d72d155c063`.
- [SA public runner README #14](https://github.com/SpineAnimator/sa-public-runner/pull/14) — `61dd4e1a4e0bd607f9439dd5b641d1c62dd327ca`.
- [SA PSD tool runner README #1](https://github.com/SpineAnimator/sa-psd-tool-runner/pull/1) — `73c477c0b97dbd9361522c4de940678d965ef052`.
- [Spine-Link project export wrapper #10](https://github.com/SpineAnimator/Spine-Link-project-export/pull/10) — `8b98e635f589d4057e8da6303eea5f21061436d8`.
- [Native-360-Editor #2](https://github.com/SpineAnimator/Native-360-Editor/pull/2) — `b8107cd6870cf8ddd55ad6efdea242140eddc643`.
- [2Spine visual audit #24](https://github.com/SpineAnimator/2Spine-visual-audit/pull/24) — `653022bda08793adcf2241411a469caad40a72fa`.
- [Spine atelier library README #1](https://github.com/SpineAnimator/spine-atelier-library/pull/1) — `b900e208bb06eaeb3d8f36f01992262618df8ab4`.
- [Spine animation library README #1](https://github.com/SpineAnimator/spine-animation-library/pull/1) — `2a7b6e3d44c1e1274ed36222afb16739325b2dea`.
- [Company history README #1](https://github.com/SYMBIOTYC/company-history/pull/1) — `c3142b33d9ec66cf197af2b63f0cc2fcc2398ca2`.
- [CY CLI source README #1](https://github.com/SYMBIOTYC/cy-cli/pull/1) — `1d715b3b30f69de7f0a7897c4557e100503b8365`.
- [CY_CLI release README #7](https://github.com/SYMBIOTYC/CY_CLI/pull/7) — `382c934a464209f368022d813a3fdec0b45a7ae5`.
- [CY_CLI macOS bridge README #8](https://github.com/SYMBIOTYC/CY_CLI/pull/8) — `f18e17a5ab0025becffaa8cf6204911f1feb4a18`.
- [CY API Worker README #1](https://github.com/SYMBIOTYC/cy-api-worker/pull/1) — `9072f251b0635c5f8324cd7c9e0049a383771e1e`.

The CYIDE README change was committed to branch `docs/cloud-links-cyide-2026-12-03` at blob `9a6207896a3be3019074c414ae1696b9ec91211b`, but PR creation was rejected by GitHub with 403 `Resource not accessible by integration`. No direct write to the default branch was made.

Existing CLOUD PR #3 was not duplicated. A review comment records a public/private documentation-link concern in its branch README; its main-branch README was separately inspected.

## 7. Remaining compliance gaps

1. Thirty-one first-party mappings remain `UNMAPPED`; each needs an authoritative component-specific sector page or a documented exception owner/remediation.
2. Public repositories cannot link to private sector pages. Public-safe sector pages are still needed for several SA and CY components.
3. The compliance CI currently validates inventory and mapping metadata, not live remote README content from every repository. A cross-repository private read must remain separately authorized.
4. The personal-owner inventory and external partner sources remain outside confirmed first-party scope until documented relationships are verified.
5. The CYIDE branch update has no reviewable PR due the GitHub integration 403.
6. The current public report intentionally omits all private deep paths and private blob IDs. A previously merged version contained private path references; this revision removes those references from the current public document. Git history was not rewritten.

**Conclusion:** The registry census is corrected to 86 metadata records, root and explicitly linked nested README coverage has been extended, and many README-only PRs are available for review. Overall ecosystem documentation-link compliance remains **PARTIAL / NOT VERIFIED**.

## 8. Additional deterministic README PRs created after the initial remediation batch

- [Worker-Registry README #5](https://github.com/SYMBIOTYC/Worker-Registry/pull/5) — `11483737d7f63794fc01464a06ce23e26a2568ac`; replaces invalid placeholder Wiki labels with the public catalog and explicit `UNMAPPED` status.
- [back-cloudflare README #1](https://github.com/SpineAnimator/back-cloudflare/pull/1) — `2357bc641497379d9f415aca075b2cdbf6920cb6`.
- [back-deno README #1](https://github.com/SpineAnimator/back-deno/pull/1) — `d5be2e31f1561acec89fa09d20a6812e32f0c848`.
- [back-supabase README #1](https://github.com/SpineAnimator/back-supabase/pull/1) — `27dd506c173376fdb2766c2f045847e0b0a86a2f`.
- [back-fly README #1](https://github.com/SpineAnimator/back-fly/pull/1) — `acedd6e4a0ad81bf3dbeeaef3611aad3f87761f4`.

The four backend adapter repositories still have placeholder-level descriptions. Their PRs add common public navigation and explicitly retain `UNMAPPED` until the adapter's maintained status, role and canonical sector page are independently established.

## 9. Inventory reconciliation PR

- [Ecosystem-Registry PR #18](https://github.com/SYMBIOTYC/Ecosystem-Registry/pull/18) — head commit `85a8ae709dedb300eab39d7736ce5d6d99438812` at the time of opening.
- Changes are limited to repository metadata, counts, sector mapping ledger, tests, review queue and public audit documentation.
- The PR is reviewable and unmerged. No CI run or successful CI check had been observed at the time of this report entry.

## 10. Further root README corrections

- [CYBORG model README #2](https://github.com/SYMBIOTYC/CY-cyborg_model/pull/2) — `ec7f05d77f034d85e452b576c64109c42c5088fc`; creates the previously missing root README, documents existing public technical pages and keeps the dedicated CYBORG Wiki mapping `UNMAPPED`.
- [Worker Registry README #5](https://github.com/SYMBIOTYC/Worker-Registry/pull/5) — `11483737d7f63794fc01464a06ce23e26a2568ac`; replaces non-resolving placeholder sector labels with a public catalog link and explicit remediation state.
- [tokio-tungstenite README #1](https://github.com/SYMBIOTYC/tokio-tungstenite/pull/1) — `86458621e58adf7b4f495b4adcb9fbec8fe0323b`.
- [tungstenite-rs README #1](https://github.com/SYMBIOTYC/tungstenite-rs/pull/1) — `edcc5f8d5f9bc2b6c16663d81d595f12fb176460`.
- [crossterm README #1](https://github.com/SYMBIOTYC/crossterm/pull/1) — `0295545180748fc2eaa8eaba15bd8a14c4701b0f`.

The three dependency repositories have repository metadata descriptions identifying their CY-specific proxy/terminal changes. Their PRs retain the upstream project documentation links, add the public Cloud entry points, and mark the exact CY sector mapping UNMAPPED pending a canonical page. These are not counted as verified sector mappings.

The CYIDE README section was committed to the branch `docs/cloud-links-cyide-2026-12-03` at commit/blob `9a6207896a3be3019074c414ae1696b9ec91211b`; the GitHub integration rejected PR creation with 403 `Resource not accessible by integration`. This remains a review blocker; no direct write to the default branch was made.


## 11. Fresh revalidation — 2026-12-04

This section supersedes the earlier README baseline counts and PR #18 CI note above. It records a fresh connected-owner listing and default-branch README fetch pass; it does not claim ecosystem-wide compliance.

### Owner census and lifecycle

- Connected owner listings returned 83 repositories: SYMBIOTYC 20 (17 public, 3 private), SpineAnimator 18 (13 public, 5 private), vladleopold 44 (30 public, 14 private), and ukraine-devs 1 (public). All 83 returned repository objects explicitly report `archived=false`.
- A separate repository-metadata lookup confirmed `ukraine-devs/Wiki` exists, is public, has default branch `main`, size 0, and `archived=false`; it remains absent from the owner-list response and is classified `EMPTY_REPOSITORY`.
- The reconciled inventory is 84 known owner-scope repository records plus two external awesome-selfhosted partner records = 86 metadata records. The 44 vladleopold repositories remain personal-owner candidates and are not attributed to SYMBIOTYC. `ukraine-devs/GracePlan` remains a separately owned candidate; its owner listing alone does not prove first-party SYMBIOTYC ownership.
- The 38 SYMBIOTYC and SpineAnimator repositories are the confirmed first-party organization scope used for the root README audit. `SpineAnimator/CYBORG` is empty; `SpineAnimator/spine-scripts` is deprecated and excluded from active remediation.

### Current first-party root README baseline

All 38 first-party repository roots were checked. Thirty-six default-branch README files were fetched; `SYMBIOTYC/CY-cyborg_model/README.md` is absent on the default branch and `SpineAnimator/CYBORG` is empty. Eleven of the 36 fetched files contain the exact required heading, Public API Wiki URL and Public Site URL:

| Repository | Path | Current README blob SHA |
|---|---|---|
| SYMBIOTYC/SYMBIOTYC-CLOUD | README.md | `2077b8a915297885034b1594adaf70a15a95a2e9` |
| SYMBIOTYC/CLOUD | README.md | `f867979eb88d7adce3caa2537ee2740da6ea948f` |
| SYMBIOTYC/CLOUD-COMPUTE | README.md | `fd14346cee4ad9276dd090cec168d452951d52b6` |
| SYMBIOTYC/CLOUD-CPU | README.md | `651b71fc5631d2ce44e41015c66dd5ffbe775896` |
| SYMBIOTYC/CLOUD-VPS | README.md | `68572161dafce70384b906ba59cfdfa6004362c2` |
| SYMBIOTYC/SYMBIOTYC-CLOUD-WIKI | README.md | `66df343c0600df3297725068f488272cbc1aade2` |
| SYMBIOTYC/Worker-Registry | README.md | `613fe3520eee5e4e2808c4419d25480d2c732d95` |
| SYMBIOTYC/Ecosystem-Registry | README.md | `ab8268c6f2f190c86917e5f6d7b60303981935ca` |
| SYMBIOTYC/SYMBIOTYC-PLUGINS | README.md | `f47f8c232c17335b900617c24617722e670c1a14` |
| SYMBIOTYC/PLUGINS | README.md | `ab64f49661f9f9cef6ce322888b7d67cd8950ec1` |
| SYMBIOTYC/GROUP | README.md | `65e0e2d9627d876aef62dae614bf45aef0ef2c79` |

The other 25 fetched root READMEs still lack at least one of those three baseline elements: `SYMBIOTYC/CYIDE`, `SYMBIOTYC/cy-cli`, `SYMBIOTYC/CY_CLI`, `SYMBIOTYC/cy-api-worker`, `SYMBIOTYC/tokio-tungstenite`, `SYMBIOTYC/tungstenite-rs`, `SYMBIOTYC/crossterm`, `SYMBIOTYC/company-history`, `SpineAnimator/back-cloudflare`, `SpineAnimator/back-deno`, `SpineAnimator/back-supabase`, `SpineAnimator/back-fly`, `SpineAnimator/spine-animator-private`, `SpineAnimator/Spine-Resize`, `SpineAnimator/spine-atelier-library`, `SpineAnimator/spine-animation-library`, `SpineAnimator/spine-web-source`, `SpineAnimator/SpineAnimator.github.io`, `SpineAnimator/sa-public-runner`, `SpineAnimator/Spine-Link-project-export`, `SpineAnimator/Native-360-Editor`, `SpineAnimator/2Spine-visual-audit`, `SpineAnimator/spine-scripts`, `SpineAnimator/sa-psd-tool-runner`, and `SpineAnimator/SA-wiki`.

The three private root READMEs that currently include the private Wiki landing page are `SYMBIOTYC/SYMBIOTYC-CLOUD`, `SYMBIOTYC/SYMBIOTYC-CLOUD-WIKI`, and `SYMBIOTYC/SYMBIOTYC-PLUGINS`. No private Wiki URL was added to a public repository in this audit.

### Sector mapping status

The current mapping ledger on the inventory-remediation branch contains 38 first-party rows: seven `VERIFIED` public component-catalog mappings and 31 `UNMAPPED` rows. The seven verified entries are `SYMBIOTYC/CLOUD`, `SYMBIOTYC/CLOUD-COMPUTE`, `SYMBIOTYC/CLOUD-CPU`, `SYMBIOTYC/CLOUD-VPS`, `SYMBIOTYC/Ecosystem-Registry`, `SYMBIOTYC/PLUGINS`, and `SYMBIOTYC/GROUP`. Their shared public catalog destination is `https://github.com/SYMBIOTYC/CLOUD/blob/main/docs/component-catalog.md`; the catalog contains the corresponding component entries. A shared architecture index or an explicit `UNMAPPED` marker is not counted as a component-specific mapping. All other first-party mappings remain unresolved pending an authoritative, visibility-safe component page.

### Independently maintained nested README coverage

The private plugin parent README links 16 package/catalog README files. Ten currently committed package READMEs were fetched from the default branch; each contains the required heading, public API/site links and private Wiki landing page, but each points only to the shared plugin workflow architecture reference, not a verified package-specific sector page. Six additional package/catalog README changes are already in open review PRs #64–#69 in `SYMBIOTYC/SYMBIOTYC-PLUGINS`; their committed head versions were fetched and compared by blob SHA:

| PR | Head commit | Committed README blob | Sector assessment |
|---|---|---|---|
| [#64](https://github.com/SYMBIOTYC/SYMBIOTYC-PLUGINS/pull/64) | `b35e4b508aad72afad7b575c1a5fb16b5729d199` | `9000a16356b6760b929452ebf3ab6ce99b8cf007` | Specific AMPHETAMIN MCP/compute documentation linked |
| [#65](https://github.com/SYMBIOTYC/SYMBIOTYC-PLUGINS/pull/65) | `6308748e226ead8a768af45267b5af1c45f13174` | `389f3c55d102f7607b4c4897bc549baea3564477` | Shared plugin architecture only; package-specific mapping not established |
| [#66](https://github.com/SYMBIOTYC/SYMBIOTYC-PLUGINS/pull/66) | `d24b35f75baa8e3ac9d3988d7298524d77f67b00` | `1f2beb3771d42b953bcb48e42c23c28f31f3713d` | Specific Spine-Link SA documentation linked |
| [#67](https://github.com/SYMBIOTYC/SYMBIOTYC-PLUGINS/pull/67) | `8d3d3ae3c12446d13bfdd088e5b4c6d000808f9f` | `fe2627e22cdbf26c62aec7f5cd8dc74de7a2acf5` | Specific Kilo AI Gateway documentation linked |
| [#68](https://github.com/SYMBIOTYC/SYMBIOTYC-PLUGINS/pull/68) | `93c11785a8ce699cc450c3ade9666a92690d078a` | `f057d935a79e6b820aecac609cbd43e9c19f3406` | Explicitly UNMAPPED; shared architecture is not component-specific |
| [#69](https://github.com/SYMBIOTYC/SYMBIOTYC-PLUGINS/pull/69) | `7776a05052d4d989d800b19f4085bff94bdce9ec` | `dc5c4f0b790277659984b8c3c17dcf006f353bf4` | Explicitly UNMAPPED; shared architecture is not component-specific |

Two additional public nested README changes were fetched at their PR heads: `SYMBIOTYC/PLUGINS` PR [#39](https://github.com/SYMBIOTYC/PLUGINS/pull/39), commit `ea67cfb81b78709c09bfc0157e00f61c7eaa8460`, blob `cce2468baebadd19363ff69ff1528f35760a2bc0`, links the public component catalog; `SYMBIOTYC/CY_CLI` PR [#8](https://github.com/SYMBIOTYC/CY_CLI/pull/8), commit `f18e17a5ab0025becffaa8cf6204911f1feb4a18`, blob `d02e6b54b3a5380a7f01bd879ce9505f84ddbb83`, includes the required heading and public links but remains explicitly UNMAPPED. These nested paths are public repository content.

The SpineAnimator root README PRs already recorded above were re-fetched at their listed commit SHAs. Their README blobs confirm the added heading and public API/site links. Most explicitly retain `UNMAPPED`; the private Spine core and SA-Wiki branches also include the private Wiki landing page. Separately, private Spine core PR [#184](https://github.com/SpineAnimator/spine-animator-private/pull/184) changes an independently maintained nested generator README; the committed version was fetched at commit `19cdc2e63ad4c16e5b8341e1accdf71d3aba45fc`, blob `3c9c7923a3a2d08ff7041a4e0ea720ab98b52e7c`, and verified to contain the required heading, private landing page, public API/site links, and the SA pipeline sector reference. The private nested path is intentionally not reproduced in this public report. No branch was merged. The CYIDE branch remains non-reviewable because the prior PR creation attempt was rejected with HTTP 403; no default-branch write was made.

### Inventory PR and CI

The existing [Ecosystem-Registry PR #18](https://github.com/SYMBIOTYC/Ecosystem-Registry/pull/18) remains open and unmerged. The prior head `b6ad777d6cad1af10758645cd347373a73eb05f4` passed workflow run [47150347196](https://github.com/SYMBIOTYC/Ecosystem-Registry/actions/runs/47150347196). The subsequent report-refresh commit on this branch also completed the `catalog-sync-tests` workflow successfully (run [47342294360](https://github.com/SYMBIOTYC/Ecosystem-Registry/actions/runs/47342294360)). The separate Proof check was skipped by its configuration, not passed. The legacy commit-status endpoint has no status entries and reports pending. The successful workflow validates registry/catalog tests; it does not validate live remote README content or prove overall documentation compliance.

**Current conclusion:** inventory reconciliation is evidence-backed and the existing README remediation branches are reviewable, but overall documentation-link compliance remains **PARTIAL / NOT VERIFIED**. The principal blockers are 31 unresolved first-party sector mappings, the 25 root README baseline gaps on default branches, two repositories without a usable root README, and nested package READMEs whose only sector reference is a shared architecture index. No automatic merge or default-branch write occurred.


## 8. Fresh owner-scope verification (2026-12-05)

A fresh authenticated owner-list pass on 2026-12-05 returned 83 repositories: SYMBIOTYC 20, SpineAnimator 18, vladleopold 44, and ukraine-devs 1. All 83 returned repository records reported `archived=false`. The returned names reconcile with the 83 corresponding owner-scope rows in `registry/repositories.csv`; no newly listed repository is missing from that inventory.

The inventory deliberately retains `ukraine-devs/Wiki` as a separately evidenced metadata-only record: the prior direct repository-metadata/tree inspection recorded it as public, `archived=false`, size 0 and empty, although it is absent from the current owner-list response. This is a listing discrepancy, not evidence that the repository is deleted or that the prior direct metadata result is invalid. A fresh repository search on 2026-12-05 independently returned `ukraine-devs/Wiki` (repository id `1474376803`), public, default branch `main`, `archived=false`, size 0. The separate direct metadata evidence therefore remains corroborated; it is an empty repository omitted by the current owner-list endpoint, not a missing repository.

The two `awesome-selfhosted` entries are external partner sources, not owner-scope assets. The 44 `vladleopold` repositories remain unverified personal-owner candidates and are excluded from confirmed SYMBIOTYC/SpineAnimator assets. `SpineAnimator/spine-scripts` remains explicitly deprecated; no repository in the fresh owner-list result is archived.

The canonical inventory on this PR branch remains 86 metadata rows: 84 owner-scope records (including the separately evidenced empty Wiki record) and two external partner records. The mapping ledger remains 38 confirmed first-party rows, with seven public catalog mappings verified and 31 unmapped. No new sector mapping was inferred from a shared catalog link or from repository naming.

PR #18 remains open and unmerged. The latest recorded PR-head commit `f098b2ab39d521ffd95d15ea7548f453c3950435` has a successful Ecosystem registry validation run (`47342716795`, completed 2026-12-04). This run re-fetched the inventory and mapping files from the PR branch and confirmed their recorded blob SHAs; the report update in this section is a subsequent documentation-only change and requires its own CI result.


## 9. Fresh connected GitHub audit — 2026-12-07

**Conclusion:** PARTIAL / NOT COMPLIANT. This update records a fresh live owner-list and README-content pass. It does not imply that prior PR-head README changes are present on default branches.

### 9.1 Owner-scope reconciliation

Fresh authenticated repository listings returned:
- `SYMBIOTYC`: 20 repositories.
- `SpineAnimator`: 18 repositories.
- `vladleopold`: 44 repositories.
- `ukraine-devs`: 1 repository.
- Total returned by the four owner listings: 83.

All 83 returned records reported `archived=false`. The returned names and default branches were inspected; the live `ukraine-devs` listing contains `GracePlan`, not `Wiki`. The separate `ukraine-devs/Wiki` metadata/search evidence recorded in section 8 is not replaced by this listing result; its current absence from the owner listing remains a listing discrepancy and it is not counted among the 83 returned records. It was previously independently evidenced as public, empty, and not archived. The 44 `vladleopold` repositories remain personal-owner candidates and are not promoted into confirmed SYMBIOTYC/SpineAnimator scope. The two `awesome-selfhosted` entries remain external partner records. `SpineAnimator/spine-scripts` remains deprecated by inventory classification; the fresh listing reports it is not archived. `SpineAnimator/CYBORG` is confirmed empty (size 0). No archive status is inferred for repositories outside the returned listings.

The canonical PR-branch inventory remains 86 metadata records (84 owner-scope records including the separately evidenced empty Wiki record, plus two external records). The first-party organization audit scope is 38 repositories (20 SYMBIOTYC + 18 SpineAnimator). Current fetched inventory blob: `a00b1c121d5260379f7590274a862fab1f808d2e` (86 data rows). Current mapping ledger blob: `5573f725c1283379c0730400498c000d63aa8a48` (38 data rows: 7 VERIFIED, 31 UNMAPPED).

### 9.2 Fresh root README fetches

All 38 confirmed SYMBIOTYC and SpineAnimator root README paths were attempted against their default branches. Thirty-six files were fetched successfully, one path returned GitHub 404 (`SYMBIOTYC/CY-cyborg_model/README.md`), and one repository returned GitHub's explicit empty-repository response (`SpineAnimator/CYBORG`). A 404 for the README path is not treated as an authorization error.

The required baseline check here means exact section heading `SYMBIOTYC Cloud — Documentation & Integration` plus the exact public API Wiki URL and Public Site URL. Eleven of the 36 fetched root README files contain all three:
- `SYMBIOTYC/SYMBIOTYC-CLOUD/README.md` — blob `2077b8a915297885034b1594adaf70a15a95a2e9`
- `SYMBIOTYC/CLOUD/README.md` — blob `f867979eb88d7adce3caa2537ee2740da6ea948f`
- `SYMBIOTYC/CLOUD-COMPUTE/README.md` — blob `fd14346cee4ad9276dd090cec168d452951d52b6`
- `SYMBIOTYC/CLOUD-CPU/README.md` — blob `651b71fc5631d2ce44e41015c66dd5ffbe775896`
- `SYMBIOTYC/CLOUD-VPS/README.md` — blob `68572161dafce70384b906ba59cfdfa6004362c2`
- `SYMBIOTYC/SYMBIOTYC-CLOUD-WIKI/README.md` — blob `c35a6f094b91ca6f5e17924f20615f2701fb22ec`
- `SYMBIOTYC/Worker-Registry/README.md` — blob `613fe3520eee5e4e2808c4419d25480d2c732d95`
- `SYMBIOTYC/Ecosystem-Registry/README.md` — blob `ab8268c6f2f190c86917e5f6d7b60303981935ca`
- `SYMBIOTYC/SYMBIOTYC-PLUGINS/README.md` — blob `f47f8c232c17335b900617c24617722e670c1a14`
- `SYMBIOTYC/PLUGINS/README.md` — blob `ab64f49661f9f9cef6ce322888b7d67cd8950ec1`
- `SYMBIOTYC/GROUP/README.md` — blob `65e0e2d9627d876aef62dae614bf45aef0ef2c79`

The other 25 fetched README files do not contain all three baseline elements:
- `SYMBIOTYC/CYIDE/README.md` — `ca551aa2a406484cd90ab73815cc704f70742560`
- `SYMBIOTYC/cy-cli/README.md` — `bb44fbe60912636a16f3908180648aa4b4d433b5`
- `SYMBIOTYC/CY_CLI/README.md` — `11f91d73460566d8949850619906964e2d0d84af`
- `SYMBIOTYC/cy-api-worker/README.md` — `f8f2010c4914075092452b9b9540be5638ae34cc`
- `SYMBIOTYC/tokio-tungstenite/README.md` — `705f8506c2c56fd2a71b55f64671e858d0dfd764`
- `SYMBIOTYC/tungstenite-rs/README.md` — `ba70ed28fc6740a2fdb6f32053def95a0340fead`
- `SYMBIOTYC/crossterm/README.md` — `8b92b50e483e5162bc4dfec7c5cbc4b8d194082e`
- `SYMBIOTYC/company-history/README.md` — `ca4e4332b618985f5a39369a939a260363ec796e`
- `SpineAnimator/back-cloudflare/README.md` — `b4f4134f5bce19ecbc1b5ce10045667c827a9d92`
- `SpineAnimator/back-deno/README.md` — `954f8e9e9c06f41a45494dae45df5f48c6c1e5f1`
- `SpineAnimator/back-supabase/README.md` — `70758c26d8350aca6402580a90b0e1975befee2a`
- `SpineAnimator/back-fly/README.md` — `2444de8690e817ef4f47755a4166f3e40d04eb94`
- `SpineAnimator/spine-animator-private/README.md` — `16134e8395f7f09f6289dfc9062d52113a85a184`
- `SpineAnimator/Spine-Resize/README.md` — `41239da7eb71a4e1bf87d7c1de5f022603d8f674`
- `SpineAnimator/spine-atelier-library/README.md` — `e2133976a55fa86831535be491fad3eca6d3fa96`
- `SpineAnimator/spine-animation-library/README.md` — `f171d943ba5e8b7897d1f56fca65fe614e91255d`
- `SpineAnimator/spine-web-source/README.md` — `17686cf3f25617480a66792c1aae5385fcf49fef`
- `SpineAnimator/SpineAnimator.github.io/README.md` — `17686cf3f25617480a66792c1aae5385fcf49fef`
- `SpineAnimator/sa-public-runner/README.md` — `0c4b8e1bf1019516c49298af932c763658c5cfa4`
- `SpineAnimator/Spine-Link-project-export/README.md` — `34fb141f1a87ad2c8290bbb0792f55bf29c47ca3`
- `SpineAnimator/Native-360-Editor/README.md` — `7f7a788ba7a57cbefc29793509dbffea01392cb1`
- `SpineAnimator/2Spine-visual-audit/README.md` — `7f7a788ba7a57cbefc29793509dbffea01392cb1`
- `SpineAnimator/spine-scripts/README.md` — `aeb0904a3d5adbb3f05126bb53e3198f896fcc09`
- `SpineAnimator/sa-psd-tool-runner/README.md` — `bb6f0b90d95f5239908f85ee92efe90a8aa814e6`
- `SpineAnimator/SA-wiki/README.md` — `2f7a9ff2b780f6d5bdb312cd02d963d8b2079b34`

The two non-file cases are `SYMBIOTYC/CY-cyborg_model/README.md` (GitHub 404; no file SHA) and `SpineAnimator/CYBORG/README.md` (repository empty; no file SHA). This produces 25 fetched baseline gaps plus two no-README exceptions. A baseline pass is not a sector-mapping pass: the mapping ledger still has 31 unresolved first-party rows. Public repositories must not be given private Wiki deep links.

### 9.3 Independently maintained nested plugin README fetches

The private plugin parent README's 12 independently maintained README targets were fetched again. The parent/child relationship is recorded by the parent README; no additional paths were guessed.

| Path | Blob SHA | Baseline |
|---|---|---|
| `catalog/README.md` | `6887836d44f7edbb5361967747bac202b883215e` | MISSING |
| `plugins/symbiotyc-remoteview/README.md` | `94ea78d7489738552acf24109e3063f66b247726` | PRESENT |
| `plugins/symbiotyc-browser/README.md` | `675e7c67641d0231a0800fe57c346154ce7e90b7` | PRESENT |
| `plugins/spine-export-check/README.md` | `17855a24ef1feb7ac656cc30dac462f92e200a4b` | PRESENT |
| `plugins/spine-text-animator/README.md` | `23bb3f941430b41e5d8ba36830004255c71307c5` | PRESENT |
| `plugins/spine-rig-builder/README.md` | `f19ace567036ad68dc882b894a20f712625d163e` | PRESENT |
| `plugins/spine-source-loader/README.md` | `543d53738f364ecdd3126d5a3cdf47e4ef3c998c` | PRESENT |
| `plugins/spine-psd-assets/README.md` | `f4bd373422436898a46e734412479d310327eaf7` | PRESENT |
| `plugins/room-photo-plan/README.md` | `bf85caf5b3e32670b8d675013f48ef56449bc088` | PRESENT |
| `plugins/photo-floor-plans/README.md` | `a6da310dbb44eb34a404663522b69b985816779c` | PRESENT |
| `plugins/bim-security/README.md` | `9312af9b4c665311a95aa120db2475b5fa6c90e5` | PRESENT |
| `plugins/amphetamine/README.md` | `73fd469c76d5d2f85bffd3ee8b281243b5190451` | MISSING |

Ten nested README files contain the required heading and both public links plus the private Wiki landing page. Most link only the shared plugin workflow hub architecture page; that shared page is not accepted as a component-specific sector mapping for each package. Some Spine-related packages also link the SA-Wiki repository, but a repository-root link alone is not evidence of an exact sector page. The catalog and AMPHETAMIN nested READMEs are baseline gaps on the current default branch. PR-head changes mentioned in older sections are not counted as default-branch compliance unless merged and re-fetched from the default branch.

### 9.4 Mapping, PR and CI state

The PR-branch mapping ledger still has 38 first-party rows: seven `VERIFIED` public catalog mappings (`SYMBIOTYC/CLOUD`, `CLOUD-COMPUTE`, `CLOUD-CPU`, `CLOUD-VPS`, `Ecosystem-Registry`, `PLUGINS`, `GROUP`) and 31 `UNMAPPED`. The common public catalog URL is a verified destination for those seven repository entries; it is not used to infer sector pages for the remaining rows.

The existing [Ecosystem-Registry PR #18](https://github.com/SYMBIOTYC/Ecosystem-Registry/pull/18) remains open and unmerged. Its previously reported PR-head commit `232f160ffba0d123ffe9ccd17453ff24179bf238` has a fresh GitHub Actions workflow run `47523890945` completed with conclusion `success`. This validates the registry workflow only, not remote README compliance. The older PRs #15 and #16 are closed as merged; PR #18 remains the active inventory/report review branch. No new duplicate PR was opened in this audit.

### 9.5 Next remediation gates

1. Resolve the 31 unmapped component-specific sector destinations from authoritative Wiki pages; do not substitute shared architecture indexes.
2. Reconcile the current root README baseline gaps and check existing PRs before creating new README-only branches.
3. Revisit the two nested plugin README gaps on the default branch; verify any existing PR branch separately and do not count unmerged changes as compliant.
4. Recursively inspect independently maintained service/tool READMEs only where parent README or registry evidence establishes the relationship.
5. Keep personal-owner repositories outside first-party scope until ownership/relationship evidence is explicit.
6. Extend CI with authenticated, visibility-aware remote README checks; the existing successful registry workflow does not perform this task.

No source-code behavior, production configuration, deployment, billing, credential, or default-branch changes were made. No PR was merged. Public report content contains no private Wiki deep paths, secrets, customer data, private logs, or artifacts.


## 10. Fresh verification — 2026-12-08

The four connected GitHub owner listings were queried again: `SYMBIOTYC` 20, `SpineAnimator` 18, `vladleopold` 44, and `ukraine-devs` 1 (83 returned repositories). The 44 personal-owner repositories remain unverified candidates, not confirmed first-party assets. No archived repositories appeared in these returned listings. The separately evidenced empty `ukraine-devs/Wiki` remains a distinct inventory record and is not counted as a result of today's owner-list call.

The canonical `main` inventory `registry/repositories.csv` was fetched at blob `39af854ea6bba202a80769b03b8ca28af2a23fe8` and contains 86 data rows. The active remediation branch inventory was also fetched (blob `a00b1c121d5260379f7590274a862fab1f808d2e`); the branch mapping ledger was fetched at blob `5573f725c1283379c0730400498c000d63aa8a48` and retains 38 first-party mappings: seven VERIFIED public component-catalog entries and 31 UNMAPPED. The component catalog remains a shared catalog destination, not proof of a unique sector page for every repository.

All 38 first-party root README paths were checked again from default branches: 36 files were fetched; 11 contain the exact required heading and both public URLs, 25 do not satisfy that three-element baseline, `SYMBIOTYC/CY-cyborg_model/README.md` returns a genuine GitHub 404, and `SpineAnimator/CYBORG` is explicitly empty. Private Cloud Wiki landing-page references are present in the three private SYMBIOTYC roots and the private `SpineAnimator/SA-wiki` root; public roots were not given private deep links. This baseline result does not mean the sector mapping requirement passes.

The private plugin parent README currently records 15 independently maintained package READMEs plus `catalog/README.md`. All 16 were fetched again. Ten package READMEs contain the required heading, both public URLs and the authorized private landing-page reference. Six remain baseline gaps (the catalog README and five package READMEs); shared architecture links do not count as component-specific sector pages. Exact private child paths are intentionally omitted from this public report.

The current PR head `e79cbe3dfaffbe0de37550d9c0d8fed0bc693ac8` has workflow run [47828125976](https://github.com/SYMBIOTYC/Ecosystem-Registry/actions/runs/47828125976) completed successfully. PR [#18](https://github.com/SYMBIOTYC/Ecosystem-Registry/pull/18) remains open, mergeable and unmerged. The successful run validates the registry workflow; it does not implement remote cross-repository README enforcement. This report-only update creates a new head and requires its own workflow result before that newer head can be marked CI-passed.

No README, source-code, deployment, production configuration, credential, billing or default-branch changes were made in this verification. No private deep paths, secrets, customer data, private logs or artifacts are included here.
