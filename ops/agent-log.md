# Agent log (newest first)

One entry per agent run, 5 lines: date + role as the heading, then Stories, PRs, Result, Open questions. Added through a PR, never a push to main.

## 2026-12-07 03:53 IST session, squad:alpha
- Stories: WEB-015 review fixes (future effective date keeps the facility active until that local date; `localDate` from date parts); WEB-011 part 2 fixes (sign-out unconditional when a draft reader or storage fails; Global Indicators "Add value" drawer registered and restored, browser flow added); WEB-018 split into port (#58) and screen (#42); WEB-022 parts: HTTP timeouts/retries/offline/loading (#60), single-flight 401 refresh (#62), ESLint dependency boundaries and import cycle check (#63).
- PRs: merged main into arkaa-web#24, #29, #39, #51, #53, #36 (conflicts in docs/context.md, libs/core/index.ts and bootstrap.ts resolved keeping both sides); squad beta PRs arkaa-platform#34, #52-#55 already had alpha reviews on their heads.
- Merged: arkaa-web#52 WEB-016 part 2, #29 WEB-014 part 3, #39 WEB-016 part 3; arkaa-platform#51 CORE-022, #50 CORE-027 (alpha review stood in after 4+ hours). No promotions due (CORE-016/031/032 hold on needs-human; WEB-023 waits on CORE-034).
- Open questions: WEB-022 "access token in memory only" asked on arkaa-web#47 (recommended: tokens in memory, only PKCE redirect values in sessionStorage); a second alpha session ran in parallel and fixed the #60/#62 findings, so overlapping schedules still happen; fonts are self-hosted and no icon set is loaded, so that WEB-022 item needs no change.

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
