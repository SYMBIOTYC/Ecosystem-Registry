# Cloud Documentation-Link Audit — complete reconciliation pass (2026-12-03)

**Status:** PARTIAL / NOT COMPLIANT. This report supersedes the first-pass coverage statements in the baseline report but does not claim ecosystem-wide compliance.
**Sources:** connected GitHub owner listings (100-item page, offset 0), `registry/repositories.csv` blob `fc330ba44b5ec1ed45c2ef447e90e50691e0ec1f`, default-branch README fetches, and authorized private README/Wiki fetches.

## 1. Exact census reconciliation

Owner listings returned 83 repositories: SYMBIOTYC 20, SpineAnimator 18, vladleopold 44, ukraine-devs 1. The registry contains 85 records:
- SYMBIOTYC: 19 records; all 19 match live owner listings. The live `SYMBIOTYC/company-history` repository is absent from the registry.
- SpineAnimator: 18 records; all 18 match live owner listings.
- vladleopold: 44 records; all 44 match live owner listings, but all remain **personal-owner / ecosystem relationship unverified**. They are not promoted to confirmed first-party scope by this census.
- ukraine-devs: 2 records. `ukraine-devs/GracePlan` matches the live listing. `ukraine-devs/Wiki` is in the registry but absent from the connected owner listing; its repository visibility/existence must not be inferred from the prior report's unverified statement.
- awesome-selfhosted: 2 external partner records; neither belongs in first-party owner counts.

Thus the 85 registry rows consist of 82 owner-list matches, one live owner-list repository omitted from the registry (`SYMBIOTYC/company-history`), one registry-only owner candidate (`ukraine-devs/Wiki`), and two external partner records. This explains why the owner listing total is 83 while the registry total is 85. The 37 first-party organization rows (19 SYMBIOTYC + 18 SpineAnimator) are all present in their respective owner listings. No archived repository was returned in the inspected 83-item listings; archived status is only established for these returned records.

## 2. First-party root README audit (38 owner-list repositories)

Every root README was fetched from the default branch. The two exceptions are distinguished: `SYMBIOTYC/CY-cyborg_model` returned 404 for README.md; `SpineAnimator/CYBORG` returned GitHub's explicit "repository is empty" response. All other 36 root README files were fetched successfully.

| Repository | README blob SHA / result | Required heading + public API Wiki + public site |
|---|---|---|
| SYMBIOTYC/CY-cyborg_model | README absent (404) | MISSING |
| SYMBIOTYC/CYIDE | ca551aa2a406484cd90ab73815cc704f70742560 | MISSING |
| SYMBIOTYC/cy-cli | bb44fbe60912636a16f3908180648aa4b4d433b5 | MISSING |
| SYMBIOTYC/CY_CLI | 11f91d73460566d8949850619906964e2d0d84af | MISSING |
| SYMBIOTYC/cy-api-worker | f8f2010c4914075092452b9b9540be5638ae34cc | MISSING |
| SYMBIOTYC/tokio-tungstenite | 705f8506c2c56fd2a71b55f64671e858d0dfd764 | MISSING |
| SYMBIOTYC/tungstenite-rs | ba70ed28fc6740a2fdb6f32053def95a0340fead | MISSING |
| SYMBIOTYC/crossterm | 8b92b50e483e5162bc4dfec7c5cbc4b8d194082e | MISSING |
| SYMBIOTYC/SYMBIOTYC-CLOUD | 2077b8a915297885034b1594adaf70a15a95a2e9 | HEADING + API + SITE |
| SYMBIOTYC/CLOUD | f867979eb88d7adce3caa2537ee2740da6ea948f | HEADING + API + SITE |
| SYMBIOTYC/CLOUD-COMPUTE | fd14346cee4ad9276dd090cec168d452951d52b6 | HEADING + API + SITE |
| SYMBIOTYC/CLOUD-CPU | 651b71fc5631d2ce44e41015c66dd5ffbe775896 | HEADING + API + SITE |
| SYMBIOTYC/CLOUD-VPS | 68572161dafce70384b906ba59cfdfa6004362c2 | HEADING + API + SITE |
| SYMBIOTYC/SYMBIOTYC-CLOUD-WIKI | 40b5e4286e8ed2ff2b970b2c8f1b596786f1faff | HEADING + API + SITE |
| SYMBIOTYC/Worker-Registry | 613fe3520eee5e4e2808c4419d25480d2c732d95 | HEADING + API + SITE |
| SYMBIOTYC/Ecosystem-Registry | b07aa418241ce3fbf765cc814c0a3090d8046a87 | MISSING |
| SYMBIOTYC/SYMBIOTYC-PLUGINS | 661f73657cc75a590cdf524e69480ff14edc2a54 | HEADING + API + SITE |
| SYMBIOTYC/PLUGINS | ab64f49661f9f9cef6ce322888b7d67cd8950ec1 | HEADING + API + SITE |
| SYMBIOTYC/GROUP | 65e0e2d9627d876aef62dae614bf45aef0ef2c79 | HEADING + API + SITE |
| SYMBIOTYC/company-history | ca4e4332b618985f5a39369a939a260363ec796e | MISSING |
| SpineAnimator/back-cloudflare | b4f4134f5bce19ecbc1b5ce10045667c827a9d92 | MISSING |
| SpineAnimator/back-deno | 954f8e9e9c06f41a45494dae45df5f48c6c1e5f1 | MISSING |
| SpineAnimator/back-supabase | 70758c26d8350aca6402580a90b0e1975befee2a | MISSING |
| SpineAnimator/back-fly | 2444de8690e817ef4f47755a4166f3e40d04eb94 | MISSING |
| SpineAnimator/spine-animator-private | 16134e8395f7f09f6289dfc9062d52113a85a184 | MISSING |
| SpineAnimator/CYBORG | Repository empty (explicit API response) | NO README |
| SpineAnimator/Spine-Resize | 41239da7eb71a4e1bf87d7c1de5f022603d8f674 | MISSING |
| SpineAnimator/spine-atelier-library | e2133976a55fa86831535be491fad3eca6d3fa96 | MISSING |
| SpineAnimator/spine-animation-library | f171d943ba5e8b7897d1f56fca65fe614e91255d | MISSING |
| SpineAnimator/spine-web-source | 17686cf3f25617480a66792c1aae5385fcf49fef | MISSING |
| SpineAnimator/SpineAnimator.github.io | 17686cf3f25617480a66792c1aae5385fcf49fef | MISSING |
| SpineAnimator/sa-public-runner | 0c4b8e1bf1019516c49298af932c763658c5cfa4 | MISSING |
| SpineAnimator/Spine-Link-project-export | 7f7a788ba7a57cbefc29793509dbffea01392cb1 | MISSING |
| SpineAnimator/Native-360-Editor | 7f7a788ba7a57cbefc29793509dbffea01392cb1 | MISSING |
| SpineAnimator/2Spine-visual-audit | 7f7a788ba7a57cbefc29793509dbffea01392cb1 | MISSING |
| SpineAnimator/spine-scripts | aeb0904a3d5adbb3f05126bb53e3198f896fcc09 | MISSING |
| SpineAnimator/sa-psd-tool-runner | bb6f0b90d95f5239908f85ee92efe90a8aa814e6 | MISSING |
| SpineAnimator/SA-wiki | 8bbf9045e8574ca71d45f9ba779a4dbb6ea4ee97 | MISSING |

Ten root READMEs contain the exact section heading, Public API Wiki URL and Public Site URL. This is only the canonical-link baseline, **not full compliance**: component-specific sector Wiki mapping is separately required and remains unresolved for most rows. The only directly verified cross-component sector destinations in the private Cloud Wiki are `Architecture/Compute-Infrastructure/README.md` and `Architecture/Compute-Infrastructure/SCP/README.md`; the compute index explicitly identifies GROUP, Worker Registry, CLOUD-COMPUTE, CLOUD-CPU, CLOUD-VPS and AMPHETAMIN. The plugin architecture document `docs/plugin-workflow-hub-architecture-2026-11-27.md` exists (blob `fec32c2f6295e9a9b4546fc53f5de34e5db7fc6d`). SA-Wiki document 75 is explicitly marked a temporary working copy, not canonical global Cloud architecture; do not use it as the Cloud-sector canonical link.

## 3. Private README and access results

Authorized GitHub contents fetches succeeded for:
- `SYMBIOTYC/SYMBIOTYC-CLOUD/README.md` (blob above; private Cloud implementation repository metadata says private).
- `SYMBIOTYC/SYMBIOTYC-CLOUD-WIKI/README.md` (blob `40b5e4286e8ed2ff2b970b2c8f1b596786f1faff`).
- `SYMBIOTYC/SYMBIOTYC-PLUGINS/README.md` (blob above; repository metadata says private).
- `SpineAnimator/spine-animator-private/README.md`, `spine-atelier-library/README.md`, `spine-animation-library/README.md`, and `SA-wiki/README.md` (blobs listed in the root table).

No private source, credentials, customer data, logs, or artifact paths are copied into public content. A 404 for a path and a repository-empty response are not treated as authorization failures. The authenticated private README fetches are positive access evidence; no private deep paths are exposed in this public report.

## 4. Independently maintained nested README files

The parent README in `SYMBIOTYC/SYMBIOTYC-PLUGINS` links to the private plugin catalog and independently maintained package README files. Twelve nested README paths were fetched:

| Path | Blob SHA | Cloud doc section |
|---|---|---|
| catalog/README.md | 195134103c74ac63d2be491bb9b5f5059db07b22 | missing |
| plugins/symbiotyc-remoteview/README.md | ce21e2497d59a7fe4965b48360cacb03c9e66375 | present |
| plugins/symbiotyc-browser/README.md | 675e7c67641d0231a0800fe57c346154ce7e90b7 | present |
| plugins/spine-export-check/README.md | 17855a24ef1feb7ac656cc30dac462f92e200a4b | present |
| plugins/spine-text-animator/README.md | 23bb3f941430b41e5d8ba36830004255c71307c5 | present |
| plugins/spine-rig-builder/README.md | f19ace567036ad68dc882b894a20f712625d163e | present |
| plugins/spine-source-loader/README.md | 543d53738f364ecdd3126d5a3cdf47e4ef3c998c | present |
| plugins/spine-psd-assets/README.md | f4bd373422436898a46e734412479d310327eaf7 | present |
| plugins/room-photo-plan/README.md | bf85caf5b3e32670b8d675013f48ef56449bc088 | present |
| plugins/photo-floor-plans/README.md | a6da310dbb44eb34a404663522b69b985816779c | present |
| plugins/bim-security/README.md | 9312af9b4c665311a95aa120db2475b5fa6c90e5 | present |
| plugins/amphetamine/README.md | 73fd469c76d5d2f85bffd3ee8b281243b5190451 | missing |

The ten package READMEs with the section contain public API and site destinations plus the access-controlled Wiki landing page; most also link the plugin workflow hub architecture. Their component-specific sector link still needs an explicit, verified per-plugin target. The catalog and AMPHETAMIN README are deterministic documentation gaps. The plugin workflow hub architecture page is a verified common architecture reference, not a substitute for every package's sector mapping.

Other root READMEs link to tool/service source or public workflow wrappers, but no additional nested README target was treated as independently maintained unless the parent README explicitly linked a README path. A complete recursive search of every repository tree remains a separate coverage item; no paths were guessed.

## 5. Sector mapping ledger

| Component family | Verified destination | State |
|---|---|---|
| Cloud compute federation: GROUP, Worker Registry, CLOUD-COMPUTE, CLOUD-CPU, CLOUD-VPS, AMPHETAMIN | Private `Architecture/Compute-Infrastructure/README.md`; SCP details: `Architecture/Compute-Infrastructure/SCP/README.md` | VERIFIED; private link only |
| Plugin hub and plugin packages | Private `docs/plugin-workflow-hub-architecture-2026-11-27.md` | VERIFIED common architecture page; per-package sector mapping incomplete |
| 2Spine / SA implementation | Private `SpineAnimator/SA-wiki` exists; document 75 explicitly says temporary working copy, not canonical Cloud architecture | SA domain exists; exact component-specific sector page not established in this pass |
| CYIDE, CY CLI, cy-api-worker, dependency mirrors, company-history, backend adapters, runners, utilities | No authoritative component-specific sector page established | UNMAPPED; do not invent |
| Private source libraries / empty CYBORG | No component-specific target established | UNMAPPED / no README |

## 6. CI and PR evidence

PR #15 remains open and unmerged: https://github.com/SYMBIOTYC/Ecosystem-Registry/pull/15. Head branch `docs/cloud-link-audit-2026-12-03`, head commit `fdd273a00a693b6cf2673b224d0782ad7cf9bf44`, base `main`. The GitHub Actions run `47114233069` for workflow `.github/workflows/registry-validation.yml` completed with conclusion `success` on that head SHA. This verifies the existing registry/catalog validation workflow only; it is not a documentation-link compliance gate.

No README-only fix PRs were opened in this pass because the sector mapping needed for safe deterministic edits is not yet verified for most components. No PR was merged and no direct write to `main` was made.

## 7. Remaining work

1. Resolve the missing registry row for live `SYMBIOTYC/company-history` and the registry-only `ukraine-devs/Wiki` record without promoting the latter to verified until owner access is established.
2. Verify lifecycle, archived/deprecated metadata and default-branch README state for every row, including all 44 personal-owner candidates; keep personal-owner relationships unverified.
3. Complete recursive tree scans for independently maintained submodule/service/tool READMEs in the 37 first-party org repositories.
4. Resolve component-specific sector pages for all unmapped components; do not reuse a broad index where a more specific canonical page is required.
5. Open separate README-only PRs only after mapping and visibility are verified. Public repositories may link only public destinations; private destinations must remain confined to private README files.
6. Add a tested, visibility-aware CI compliance checker. Existing registry validation is not a documentation compliance check.
7. Re-fetch every committed README and report exact head SHAs and CI evidence after each PR.

**Conclusion:** The 85-row registry vs 83 owner-list difference is reconciled as above. Root README fetch coverage is 38/38 repositories (36 files, one missing README, one empty repository). Ten of 36 fetched root READMEs have the required heading and public API/site links. Twelve nested README paths were audited. Ecosystem-wide compliance remains **NOT VERIFIED**.


## 8. Follow-on documentation PRs and machine-gate evidence (2026-12-03)

### Central registry and CI gate
- Audit report PR #15: https://github.com/SYMBIOTYC/Ecosystem-Registry/pull/15. Report commit currently on `docs/cloud-link-audit-2026-12-03`; prior baseline workflow run `47114233069` completed `success`.
- Compliance-gate PR #16: https://github.com/SYMBIOTYC/Ecosystem-Registry/pull/16. Head SHA `3a7f73785c5893b2ad2a1b893271a51dfd8c7946`; changed files include the mapping ledger, validator, tests, workflow, and central README. The `catalog-sync-tests` check run `47138229634` completed `success`. The new gate checks registry mapping completeness, visibility parity, public-only sector URLs, central README canonical links, and requires a VERIFIED sector mapping for newly added first-party registry rows. It deliberately does not claim remote cross-repository README enforcement; private repository reads require a separate authorized audit identity.
- Proposed mapping ledger contains 37 first-party organization rows. Seven have verified public component-catalog destinations: `SYMBIOTYC/CLOUD`, `CLOUD-COMPUTE`, `CLOUD-CPU`, `CLOUD-VPS`, `Ecosystem-Registry`, `PLUGINS`, and `GROUP`. The remaining 30 rows are explicitly `UNMAPPED`; no private Wiki deep paths are stored in the public registry.

### Deterministic README-only PRs
- `SYMBIOTYC/CLOUD-COMPUTE/README.md`: PR #7 https://github.com/SYMBIOTYC/CLOUD-COMPUTE/pull/7; commit `39c1cd5a73c90ab434ffa78f2791863222bbddd3`; blob `96ecf35b141a9510616684c77f7152f8fa313a2b`. Both repository validation and Ubuntu bootstrap checks completed successfully.
- `SYMBIOTYC/CLOUD-CPU/README.md`: PR #7 https://github.com/SYMBIOTYC/CLOUD-CPU/pull/7; commit `dbea1a541e7e4b42ba43585fd66ef4da146583a6`; blob `87c594e0ec336bbd007deba0b80703fcc4a32889`. Both repository validation and Ubuntu bootstrap checks completed successfully.
- `SYMBIOTYC/CLOUD-VPS/README.md`: PR #7 https://github.com/SYMBIOTYC/CLOUD-VPS/pull/7; commit `25471af48d7b6312a8e3abb27af06977308255f6`; blob `0ea13596868e0b5dc7c1b71f9e5c920ac298f9a5`. Both repository validation and Ubuntu bootstrap checks completed successfully.
- `SYMBIOTYC/GROUP/README.md`: PR #32 https://github.com/SYMBIOTYC/GROUP/pull/32; commit `cb7dd3f50e5796bd06593f3757e0fa7de7dbc414`; blob `4fd56e061ed5b82fdbca46128262a69cb68b7941`. Schema conformance passed; runtime tests were still in progress at the time of this report update.
- `SYMBIOTYC/PLUGINS/README.md`: PR #38 https://github.com/SYMBIOTYC/PLUGINS/pull/38; commit `e5fd88d75990aaecfcf5e8ae52a018b9bd94df31`; blob `a26dd535194925a255fb4d2e904849ab26e461a9`. Event-contract validation completed successfully.
- `SYMBIOTYC/CLOUD/README.md` was not given a duplicate README PR because existing open PR #3 already changes that README: https://github.com/SYMBIOTYC/CLOUD/pull/3. A review comment records that its branch README includes a private Cloud Wiki URL and asks that the private URL be removed before merge. The current main README does not contain that URL. No automatic merge or branch modification was performed.

### Private plugin README PRs
- `SYMBIOTYC/SYMBIOTYC-PLUGINS/plugins/amphetamine/README.md`: PR #64 https://github.com/SYMBIOTYC/SYMBIOTYC-PLUGINS/pull/64; commit `b35e4b508aad72afad7b575c1a5fb16b5729d199`; blob `9000a16356b6760b929452ebf3ab6ce99b8cf007`. Verified the required heading, public API/site links, private Wiki landing page, and exact Compute Infrastructure / AMPHETAMIN MCP sector document.
- `SYMBIOTYC/SYMBIOTYC-PLUGINS/catalog/README.md`: PR #65 https://github.com/SYMBIOTYC/SYMBIOTYC-PLUGINS/pull/65; commit `6308748e226ead8a768af45267b5af1c45f13174`; blob `389f3c55d102f7607b4c4897bc549baea3564477`. Verified the required heading, public API/site links, private Wiki landing page, and plugin workflow architecture page.
- Both PRs change exactly one README path. No CI result beyond the observed skipped Proof checks is claimed for these two PRs.

All listed PRs remain reviewable and unmerged. This pass did not write directly to any default branch or modify production configuration, credentials, source-code behavior, or deployments.
