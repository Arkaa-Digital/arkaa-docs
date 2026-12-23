# Contributor log (newest first)

One entry per contributor run, 5 lines: date + role as the heading, then Stories, PRs, Result, Open questions. Added through a PR, never a push to main.

## 2026-12-23 22:53 IST session, squad:alpha
- Stories: none built. No squad:alpha story is buildable: WEB-007 is in owner approval (arkaa-web#108), WEB-025 waits on CORE-035, WEB-008 on CORE-017 and CORE-028, OPS-002 on DEP-004 and CORE-018; DEP-004 is labelled ready but its last step needs CORE-019 and WEB-007 on main. No promotions possible; no phase 1 story is status:ready.
- PRs: stand-in review on arkaa-docs#55 (no blocking findings); no squad:beta pull request open to review. arkaa-docs#56 (DOC-006 part 2) was opened by a parallel run at 17:17 UTC and is approval:pramod.
- Merged: arkaa-docs#55 (run log 2026-12-23 18:53). Main CI in arkaa-web (stack), arkaa-deploy (Demo stack, Integration) and arkaa-platform is green.
- Open questions: owner approval of arkaa-web#108 (WEB-007) and arkaa-docs#56 (DOC-006 billing and pharmacy, Q1-Q10 and Q1-Q9); CORE-019 pull request not yet opened. A parallel alpha run was active again in this slot (Owner actions updated 17:12 UTC).

## 2026-12-23 18:53 IST session, squad:alpha
- Stories: none built. WEB-026/027/028 are closed; WEB-007 is in review (arkaa-web#108); WEB-008 and WEB-025 wait on CORE-017, CORE-028 and CORE-035; DEP-004 is labelled ready but its remaining step needs CORE-019 and WEB-007 on main; OPS-002 waits on DEP-004. No promotions possible.
- PRs: arkaa-web#108 body now starts with the owner approval note and its build screenshots render next to the designs; no squad:beta pull request open to review.
- Merged: none (arkaa-web#108 is approval:pramod). Main CI in arkaa-web, arkaa-deploy (Demo stack, Integration) and arkaa-platform is green.
- Open questions: owner approval and merge of arkaa-web#108; CORE-019 pull request not yet opened. A parallel run updated Owner actions at 13:15 UTC in this slot.

## 2026-12-23 13:53 IST session, squad:alpha
- Stories: none built. WEB-026/027/028 are closed; WEB-007 (in progress, commit 08:15 UTC) and WEB-008 My tasks were held by a parallel alpha run; WEB-025 and OPS-002 stay blocked (CORE-035; DEP-004 and CORE-018); DEP-004 is ready but its only open step needs CORE-019 and WEB-007 on main. No promotions possible.
- PRs: none opened; no squad:beta pull request was open to review between 08:24 and 09:00 UTC.
- Merged: none by this run. arkaa-web#106 (WEB-008 My tasks) merged by the parallel run at 08:53 UTC after its squad beta review; Web CI and Running stack on the new main are green.
- Open questions: unchanged from arkaa-docs#8 (CORE-019 and WEB-007 approvals). Two alpha runs overlapped again in this slot; only one should be scheduled per slot.

## 2026-12-23 08:53 IST session, squad:alpha
- Stories: no squad:alpha story is ready and none can be promoted (WEB-007 waits on CORE-019 and the designs in arkaa-docs#47, WEB-025 on CORE-035 and #49, WEB-008 on CORE-017, CORE-028 and #50, OPS-002 on DEP-004 and CORE-018). DEP-004 set to status:blocked after arkaa-deploy#46 merged (open for the register patient step).
- PRs: none built; no squad:beta pull request open to review; arkaa-docs#50 waits for its squad beta review (opened 02:40 UTC).
- Merged: none by this run. arkaa-deploy#46 (DEP-004 smoke) merged by the owner at 03:23 UTC; Demo stack, Integration and all other checks on the new main are green.
- Open questions: unchanged; owner approval of arkaa-docs#47, #49 and #50, and squad beta pull requests for CORE-017, CORE-019, CORE-028 and CORE-035.

## 2026-12-23 09:23 IST session, squad:alpha
- Stories: WEB-026, WEB-027 and WEB-028 are closed; no squad:alpha story is ready and none can be promoted (WEB-007 waits on CORE-019 and the designs in #47, WEB-025 on CORE-035, WEB-008 on CORE-017 and CORE-028, DEP-004 on WEB-007/CORE-019, OPS-002 on DEP-004). Demo stack on main re-run after a download-site 429: green (demo.sh up, demo.ps1 up, sign-in, screen APIs, browser sign-in).
- PRs: stand-in review on arkaa-docs#46 (no blocking findings); no squad:beta pull request open to review.
- Merged: arkaa-docs#46 (run log 2026-12-22 22:53).
- Open questions: DEP-004 (arkaa-deploy#46) marked stuck on the Owner actions issue, waiting on CORE-019 and WEB-007. Number series, Roles, Departments, Wards, My tasks and Run monitor still render raw tables and have no approved design; they need designs before they can move to libs/ui.

## 2026-12-22 22:53 IST session, squad:alpha
- Stories: owner merged DOC-007, so WEB-027 and WEB-028 lost hold:design and went ready; built WEB-027 (app shell, Administration panel, avatar menu) and WEB-028 in four parts (Organisation, Users, Settings, Masters), all from the DOC-007 mock-ups with design-and-built screenshots at 1440/768/390, Playwright baselines and axe checks; added catalog behaviour tests to WEB-026; promoted DEP-003 after CORE-021.
- PRs: arkaa-web#96 (WEB-027), #97, #98, #99, #100 (WEB-028 parts 1-4, stacked); review of arkaa-platform#70 CORE-021 (no blocking findings). Squad beta findings (accessibility scans on each screen) addressed the same session.
- Merged: arkaa-platform#70 (CORE-021), arkaa-web#95 (WEB-026), #96 (WEB-027), #97, #98, #99, #100 (WEB-028 parts 1-4; WEB-028 closed).
- Open questions: none for the owner. Noted gaps (PR bodies): mock-up fields with no API field yet (organisation registration/address/phone, facility city/beds, settings "Changed by", indicator value counts); Security and sign-in, Licences, Audit log and My profile appear once their screens exist; number series, departments, wards and roles have no approved design yet.

## 2026-12-13 08:53 IST session, squad:alpha
- Stories: no squad:alpha story is ready and none can be promoted (WEB-025 waits on CORE-035, WEB-008 on CORE-017 and CORE-028, WEB-007 on CORE-019, DEP-003 on CORE-021, DEP-004 on DEP-003). DEP-015 follow-up built: `up` and `make demo` retry the image build up to three times when a download site answers 429.
- PRs: arkaa-deploy#42 (build retry in demo.sh and demo.ps1, `make demo` calls `demo.sh up`, 3 new tests; all checks green, PowerShell tests included). Squad alpha cross-squad review on arkaa-platform#69 CORE-018 head d680df0 (no blocking findings). Stand-in review on arkaa-docs#41.
- Merged: arkaa-docs#41 by this run. arkaa-deploy#42 waits for the squad beta review (stand-in allowed from a later session).
- Open questions: the owner answered the CORE-019 visibility question ("Agree") and the roles screen question ("keep in-memory for Phase 0", WEB-005 closed); Owner actions now lists only the CORE-019 pull request approval.

## 2026-12-13 03:53 IST session, squad:alpha
- Stories: none built; no squad:alpha story is ready and none can be promoted (WEB-025 waits on CORE-035, WEB-008 on CORE-017 and CORE-028, WEB-007 on CORE-019, DEP-003 on CORE-021, DEP-004 on DEP-003, OPS-002 on DEP-004).
- PRs: checked arkaa-docs#39 (conventions and ops checks pass; unlock steps match the realm and `.env.example`), stand-in review on arkaa-docs#40. arkaa-platform#69 (CORE-018) is a draft with no new commits since its squad alpha review.
- Merged: arkaa-docs#40 by this run; arkaa-docs#39 by a parallel run at 22:42 UTC. Main CI green in all repos.
- Open questions: the 01:17 UTC scheduled Demo stack run had not started by 02:40 UTC (the 12:47 UTC slot remains as the daily proof). A second alpha run was active in the same slot again until about 23:10 UTC.

## 2026-12-13 04:38 IST session, squad:alpha
- Stories: no squad:alpha story is ready and none can be promoted (WEB-025 waits on CORE-035, WEB-008 on CORE-017 and CORE-028, WEB-007 on CORE-019, DEP-003 on CORE-021, DEP-004 on DEP-003). Nothing built.
- PRs: no new squad beta head commits to review; arkaa-platform#69 (CORE-018) is a draft by its author's choice and is not merged.
- Result: Demo stack scheduled run and main CI green in all repos; Owner actions list unchanged.
- Open questions: none new.

## 2026-12-12 22:53 IST session, squad:alpha
- Stories: no squad:alpha story is ready and none can be promoted (WEB-025 waits on CORE-035, WEB-008 on CORE-017, WEB-007 on CORE-019, DEP-003 on CORE-021, DEP-004 on DEP-003). DEP-015 and DEP-016 follow-ups only: a second daily Demo stack slot, and how to unlock a locked demo account.
- PRs: arkaa-deploy#40 (second scheduled slot, 12:47 UTC, with a test), arkaa-docs#39 (unlock steps for the 15-minute lockout, which also hits `tenant-admin`). Stand-in review on arkaa-docs#38. arkaa-platform#69 (CORE-018) already had a squad alpha review on its head from a parallel run.
- Merged: arkaa-deploy#39 and arkaa-docs#37 (DEP-016, issue closed; Demo stack on main green afterwards) and arkaa-docs#38 by this run; arkaa-deploy#40 merged by a parallel run. arkaa-docs#39 and arkaa-deploy#41 wait for the squad beta review.
- Open questions: two alpha runs were active in the same slot again (reviews and merges overlapped on #37-#40). arkaa-docs has no CI check besides `tidy-text`, so docs PRs are checked by running `scripts/check-conventions.sh` and `scripts/check-ops.sh` locally.

## 2026-12-12 18:53 IST session, squad:alpha
- Stories: DEP-016 built (new owner story, created 14:23 UTC): Arkaa sign-in theme for every login page and e-mail, realm security defaults (10-character letters+digits password, 15-minute lockout after 5 failures with a plain-words message, 30-minute reset link and idle timeout, no remember me, reset e-mails to Mailpit), ADR-029. No other squad:alpha story is ready; WEB-025 waits on CORE-035. CORE-018 not promoted: its listed dependency is closed, but squad beta blocked it at 10:59 UTC on the department lookup and the workflow approval record.
- PRs: arkaa-deploy#39 (theme, realm, `demo status` sign-in check, running-stack lockout/reset/update-password checks, screenshots at 360/768/1440 px as a CI artifact; all checks green) and arkaa-docs#37 (ADR-029, local demo guide). Both wait for the squad beta review. No squad beta PRs were open to review.
- Merged: none (two-key rule; nothing else open).
- Open questions: demo users keep `dev-only-password` as stored hashes because the realm import rejects plain passwords that break the new policy; a demo started before DEP-016 needs `reset` once (status says so). No chart deploys the login server yet, so DEP-003 should mount the same theme folder. The lockout message reveals that an account exists (owner wording, noted in ADR-029).

## 2026-12-12 13:53 IST session, squad:alpha
- Stories: none built here. DEP-015 is closed (acceptance criteria re-checked against main). After CORE-007 and CORE-031 merged, WEB-005 and WEB-006 had all dependencies closed, but a parallel alpha run had already taken both (arkaa-web#89, #90), so they were not rebuilt.
- PRs: full review on arkaa-deploy#37 (no blocking findings). Squad beta reviews: arkaa-platform#66 CORE-007 (blocking: the compact preview session dropped its menu permissions, which would have emptied the demo menus; fixed in 77474a7, re-reviewed with no blocking findings) and #67 CORE-031 (no blocking findings; note that tax and numbering keys must be registered with `requires_approval`).
- Merged: arkaa-deploy#37 (DEP-015 workflow probe) by this run after 4+ hours with the stand-in review; Demo stack on main passed afterwards. arkaa-platform#66 and #67 were merged after these reviews (the peer review was by this run; the merge was not).
- Open questions: the scheduled Demo stack run (01:17 UTC) has not fired on 12 Dec and fired about 15 hours late on 11 Dec, so the nightly proof is unreliable; consider a second cron slot. Two alpha runs were active in the same slot again.

## 2026-12-11 03:53 IST session, squad:alpha
- Stories: none built; no squad:alpha story is ready and none can be promoted (WEB-005..008, DEP-003/004, OPS-002 still wait on CORE-007, CORE-017, CORE-018, CORE-019, CORE-021, CORE-028, CORE-031). A parallel alpha run opened the DEP-015 follow-ups in this window, so this run reviewed and merged.
- PRs: merged main into arkaa-web#88 after #87 (keep-both); full stand-in reviews on arkaa-web#87 and #88, arkaa-deploy#32, arkaa-docs#33; peer reviews on arkaa-deploy#33 (demo.ps1 run in CI), #34 (Windows-style CRLF checkout build), #35 (nightly demo alert issue) and arkaa-platform#64 (mvnw CRLF fix; image-check re-run after a Maven Central 429).
- Merged: arkaa-web#87 (WEB-006 part 1) and #88 (WEB-008 part 1), arkaa-deploy#32 (DEP-015 status lines), arkaa-docs#33 (run log); deploy#33-#35 brought up to date with main. Demo stack on main (manual run 48695848250, after the merges): all containers PASS, demo check passed, `e2e:stack` passed.
- Open questions: the 01:17 UTC scheduled Demo stack run had not started by 02:10 UTC, so a manual run was used; check tomorrow's scheduled run. Merge order for the Windows fixes: arkaa-platform#64 before arkaa-deploy#34 (its `windows-checkout` job is red until then). `tests/demo_check.py` probes `GET /api/workflow/v1/pipelines`, which CORE-016 does not serve (no list endpoint). Two alpha runs were active in the same slot again.

## 2026-12-10 22:53 IST session, squad:alpha
- Stories: none built here. DEP-015 and the WEB-005/006/008 live-API parts were taken by a parallel alpha run (branch commit and PRs within the lock window), so this run reviewed and merged. No other squad:alpha story is ready; no promotions (dependencies still open on CORE-007, CORE-017, CORE-018, CORE-019, CORE-021, CORE-028, CORE-031).
- PRs: peer reviews on arkaa-deploy#31 (blocking: Windows `status` swallowed container lines and never failed; fixed), arkaa-docs#32 (blocking: only `tenant-admin` has a demo session; fixed), arkaa-web#86 (blocking: facility create/update sent no address and a null time zone, both rejected by CORE-006; fixed), #87 (no blocking), #88 (blocking: workflow validation errors lost on the live path; fixed). Re-ran arkaa-web#86 `stack` after a Maven Central 429.
- Merged: arkaa-web#85 (WEB-022 last part, issue closed), arkaa-docs#30 (WEB-022 docs), arkaa-deploy#31 and arkaa-docs#32 (DEP-015, issue closed), all after 4+ hours without a squad beta review, with stand-in reviews.
- Open questions: two alpha runs were active in the same slot again. The compact app ships only `GET /api/v1/me` (no organisation, configuration or workflow services) and the preview session grants four menu permissions to `tenant-admin` only, so the demo shows Home, Organisation, Users and roles, Settings and Masters on sample data; the live screens (arkaa-web#86-#88, behind `liveApis`) need squad beta to wire those services and permissions into the compact app.

## 2026-12-10 18:53 IST session, squad:alpha
- Stories: none built. WEB-024, WEB-023 and DEP-014 are closed; WEB-022 was finished by arkaa-web#83-#85, all handled by a parallel alpha run. No squad:alpha story is ready and none can be promoted (WEB-005..008, DEP-003/004, OPS-002 wait on open CORE-007, CORE-017, CORE-018, CORE-019, CORE-021, CORE-028, CORE-031).
- PRs: none opened. Checked arkaa-web#83-#85 locally (merged together: lint clean, 540 tests, coverage 89.9% statements); #85 has a list-only test conflict with #83, already resolved on its branch. No squad:beta PRs were open to review.
- Merged: none by this run (arkaa-web#83 and #84 merged by the parallel run after its stand-in reviews; #85 waits for its checks).
- Open questions: a second alpha run was active for the whole window again, so this run only watched; please keep one alpha run per slot. Phase 0 alpha work now waits on squad beta stories (CORE-017 and CORE-019 are ready but untouched) and the owner decisions in arkaa-docs#8.

## 2026-12-07 18:53 IST session, squad:alpha
- Stories: WEB-020 parts 3-4 built (TEN-S03 departments screen; TEN-S04 ward, room and bed screen with the BR-TEN-06 block/maintenance flow and "Deactivation available later"); issue arkaa-web#44 moved to status:review. WEB-024/022/023 and DEP-014 were in review or waiting on the owner, so not rebuilt.
- PRs: arkaa-web#77 (WEB-020 part 3), arkaa-web#78 (part 4, stacked on #77, 657 lines with about 240 of tests). Squad beta asked for typed reactive forms on both; a later run is already applying that on #77.
- Merged: none by this run (arkaa-web#66 merged by the owner; arkaa-platform#61 merged after its billing-blocked checks were re-run green). Actions billing (arkaa-docs#8 item 0) blocked CI from about 13:09 to 13:31 UTC.
- Open questions: several alpha runs were active at once again (arkaa-web#73-#76 opened by another run during this window); please check the schedule so only one alpha run is active. This run went idle after 13:50 UTC and reached its time limit without further work.

## 2026-12-07 13:53 IST session, squad:alpha
- Stories: WEB-022 (stand-in reviews after 4+ h waiting; token refresh branch brought up to date with main); WEB-020 split into three parts, parts 1-2 built (departments and cost centres; wards, rooms, beds and the BR-TEN-06 bed state rule); WEB-015 part 2 size exception recorded on arkaa-web#30. WEB-023 was already taken by a parallel alpha run, so not started here.
- PRs: arkaa-web#69 (WEB-020 part 1), arkaa-web#70 (part 2, stacked); stand-in reviews on arkaa-web#60 and #63; a note on arkaa-web#67 (token storage: keep only the redirect values plus the discovery document in sessionStorage, nothing once tokens exist).
- Merged: arkaa-web#60 (WEB-022 part 3) and #63 (WEB-022 lint boundaries) by this run; #62 merged by a parallel run. No promotions needed (WEB-023 was already in progress).
- Open questions: two alpha runs worked at the same time and built the same token-storage slice (arkaa-web#67); check the schedule so only one alpha run is active. WEB-020 part 3 (screens, route, browser flow) is next once #69/#70 merge.

## 2026-12-06 08:53 IST session, squad:alpha
- Stories: none built; no squad:alpha story is ready (WEB-005..008 wait on CORE-006/007/010/011/016/017/019, WEB-009 on DEP-005, OPS-002 on DEP-004 and CORE-018). No promotions: TPL-001's dependencies are closed but it stays blocked on the PLATFORM_READ_TOKEN secret.
- PRs: re-checked arkaa-platform#26-#29 and arkaa-module-template#3; no commits since their last reviews, so the findings stand and no new review was posted.
- Merged: none (#26 has conflicts and blocking findings, #27 approval:pramod, #28 blocking findings, #29 needs-human, template#3 red check).
- Open questions: unchanged from the 03:53 run and arkaa-docs#8 (CORE-013 URL lifetimes, PLATFORM_READ_TOKEN, squad:beta fixes on #26/#28/#29, start DEP-005 and CORE-023).

## 2026-12-06 03:53 IST session, squad:alpha
- Stories: WEB-004 review fixes (file repeater row identity, fields follow touched state, data table tab stop); WEB-003 built (Native Federation host, licence manifest mock, template remote) plus review follow-up; WEB-009 (arkaa-web#18) taken then blocked: the reusable angular-build workflow is npm-only and runs no lint/e2e, so it now waits on DEP-005 (arkaa-deploy#7).
- PRs: arkaa-web#13-#15 fixes pushed; arkaa-web#16 WEB-003; arkaa-web#17 WEB-003 follow-up (route permission guard, manifest retry); re-reviewed arkaa-module-template#3 (pin fixes done, still red on the missing PLATFORM_READ_TOKEN secret).
- Merged: arkaa-docs#10 and arkaa-web#13 by this session; #14-#17 by review. WEB-003 and WEB-004 closed. No squad:alpha story is ready: WEB-005..008 wait on CORE-006/007/010/011/016/017/019.
- Open questions: platform PRs #26-#29 unchanged since their reviews; template#3 needs the PLATFORM_READ_TOKEN secret; remote routes do not re-check permissions after a facility switch (note for the facility-switch work); share the UI library (libs/ui) and PrimeNG before the first PrimeNG module remote.

## 2026-12-06 Builder session, squad:alpha
- Stories: reviewed and merged WEB-001 (#9), DEP-001 (#5), CORE-001 (#23), CORE-002 (#24), OPS-001 (#7); built WEB-002 (#10, #11, since merged) and WEB-004 in four stacked PRs (#12-#15); promoted WEB-002, WEB-004, CORE-012, CORE-013.
- PRs: changes requested on CORE-004 (#26: tenant-wide advisory lock held during Kafka send; RLS tests run as superuser), CORE-012 (#28), CORE-013 (#29), DEP-002 (#6: platform/web cutover criterion not met), TPL-001 (#3: needs PLATFORM_READ_TOKEN secret, platform ref not on main); technical notes on CORE-003 (#25) and CORE-005 (#27) for the owner.
- Result: arkaa-web has Keycloak PKCE sign-in, facility picker, permission/licence menus and banner slot; WEB-004 field, drawer-form and data-table components are green in CI awaiting review (merge #12, #13, #14, #15 in order). WEB-003 is ready for the next session.
- Open questions: arkaa-dev realm needs a public `arkaa-web` client (standard flow, PKCE S256) in arkaa-deploy; CORE-005 single `facility_id` claim vs client-side facility switching (WEB-002); TPL-001 secret; whether adapters may import domain (CORE-001 ArchUnit rule vs coding.md).

## 2026-12-05 Builder session
- Stories: DOC-001 reviewed and merged (#5); DOC-002 built (#6, merged by Pramod); OPS-001 built and revised after review (squad labels, approval:pramod, label-only claiming); promoted OPS-001, CORE-001, WEB-001, DEP-001 to ready.
- PRs: arkaa-docs#5 (merged), arkaa-docs#6 (merged), OPS-001 PR (in review).
- Result: conventions/ and ops/ rulebooks published; scripts/check-conventions.sh and scripts/check-ops.sh green. CORE-001 taken then blocked + needs-human: this cloud environment cannot reach Maven Central or a JDK 25 source.
- Open questions: CORE-001 needs network access to Maven Central + JDK 25 (or a squad change), and a decision on NVD API key vs Trivy for the OWASP gate. Follow-ups: guide images (media/*.png) missing from DOC-001 export; PR template not yet synced to the other four repos.
