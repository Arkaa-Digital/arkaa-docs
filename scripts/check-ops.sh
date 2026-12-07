#!/usr/bin/env bash
# Checks the OPS-001 acceptance criteria. Run from the repo root: scripts/check-ops.sh
set -u
fail=0
ok()  { echo "ok   $1"; }
bad() { echo "FAIL $1"; fail=1; }
need_file() { [ -s "$1" ] && ok "$1 exists" || bad "$1 missing or empty"; }
need_text() { grep -qiF -- "$2" "$1" 2>/dev/null && ok "$1 mentions '$2'" || bad "$1 does not mention '$2'"; }
lack_text() { grep -qiF -- "$2" "$1" 2>/dev/null && bad "$1 still says '$2'" || ok "$1 does not say '$2'"; }

# AC1: four prompts, each standalone and consistent with CONTRIBUTING.md and the REST-only setup
for p in planner builder reviewer reporter; do
  f=ops/runbooks/$p.md
  need_file "$f"
  need_text "$f" "CONTRIBUTING.md"
  need_text "$f" "gh api"
  need_text "$f" "needs-human"
  need_text "$f" "ops/board.md"
  lack_text "$f" "commit to main"
  lack_text "$f" "{org}"
  lack_text "$f" "lane:"
  lack_text "$f" "taken by"
  need_text "$f" "approval:pramod"
done
need_text ops/runbooks/builder.md "status:review"
need_text ops/runbooks/builder.md "auto-merge-ok"
need_text ops/runbooks/builder.md "Demo steps"
need_text ops/runbooks/reviewer.md "squash"
need_text ops/runbooks/reviewer.md "own PR"
need_text ops/runbooks/planner.md "Depends on"
need_text ops/runbooks/planner.md "squad:alpha"
need_text ops/runbooks/builder.md "arkaa-web"
need_text ops/runbooks/reporter.md "Daily report"

# AC2: schedule in IST, one row per prompt
f=ops/schedule.md
need_file "$f"
need_text "$f" "IST"
need_text "$f" "Asia/Kolkata"
for p in PLANNER BUILDER REVIEWER REPORTER; do need_text "$f" "$p"; done

# AC3: board automation rules documented
f=ops/board.md
need_file "$f"
for t in status:blocked status:ready status:in-progress status:review needs-human approval:pramod auto-merge-ok \
         "Depends on" "REST" "GraphQL" "squad:alpha" "squad:beta" "title prefix" "labels only" \
         "other than the one that opened"; do need_text "$f" "$t"; done
lack_text "$f" "lane:"
lack_text "$f" "taken by"

# AC4: run log started, newest first, with the 5-line entry format
f=ops/run-log.md
need_file "$f"
need_text "$f" "newest first"
grep -qE '^## [0-9]{4}-[0-9]{2}-[0-9]{2}' "$f" && ok "$f has a dated entry" || bad "$f has no dated entry"

# Neutral wording: ops docs and context carry no @-mentions
for f in ops/*.md ops/runbooks/*.md docs/context.md; do
  if grep -qE '(^|[^=])@[a-z]' "$f"; then bad "$f has @-mentions"; else ok "$f has no @-mentions"; fi
done

# Prompts and board are linked from ops/README.md
need_file ops/README.md
for t in runbooks/planner.md runbooks/builder.md runbooks/reviewer.md runbooks/reporter.md schedule.md board.md run-log.md; do
  need_text ops/README.md "($t)"
done

[ $fail -eq 0 ] && echo "ALL CHECKS PASSED" || echo "CHECKS FAILED"
exit $fail
