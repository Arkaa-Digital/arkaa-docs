#!/usr/bin/env bash
# Checks the OPS-001 acceptance criteria. Run from the repo root: scripts/check-ops.sh
set -u
fail=0
ok()  { echo "ok   $1"; }
bad() { echo "FAIL $1"; fail=1; }
need_file() { [ -s "$1" ] && ok "$1 exists" || bad "$1 missing or empty"; }
need_text() { grep -qiF -- "$2" "$1" 2>/dev/null && ok "$1 mentions '$2'" || bad "$1 does not mention '$2'"; }
lack_text() { grep -qiF -- "$2" "$1" 2>/dev/null && bad "$1 still says '$2'" || ok "$1 does not say '$2'"; }

# AC1: four prompts, each standalone and consistent with AGENTS.md and the REST-only setup
for p in planner builder reviewer reporter; do
  f=ops/prompts/$p.md
  need_file "$f"
  need_text "$f" "AGENTS.md"
  need_text "$f" "gh api"
  need_text "$f" "needs-human"
  need_text "$f" "ops/board.md"
  lack_text "$f" "commit to main"
  lack_text "$f" "{org}"
done
need_text ops/prompts/builder.md "status:review"
need_text ops/prompts/builder.md "auto-merge-ok"
need_text ops/prompts/builder.md "Demo steps"
need_text ops/prompts/reviewer.md "squash"
need_text ops/prompts/reviewer.md "own PR"
need_text ops/prompts/planner.md "Depends on"
need_text ops/prompts/planner.md "@codex"
need_text ops/prompts/reporter.md "Daily report"

# AC2: schedule in IST, one row per prompt
f=ops/schedule.md
need_file "$f"
need_text "$f" "IST"
need_text "$f" "Asia/Kolkata"
for p in PLANNER BUILDER REVIEWER REPORTER; do need_text "$f" "$p"; done

# AC3: board automation rules documented
f=ops/board.md
need_file "$f"
for t in status:blocked status:ready status:in-progress status:review needs-human auto-merge-ok \
         "Depends on" "REST" "GraphQL" "lane:claude" "lane:codex" "title prefix"; do need_text "$f" "$t"; done

# AC4: agent log started, newest first, with the 5-line entry format
f=ops/agent-log.md
need_file "$f"
need_text "$f" "newest first"
grep -qE '^## [0-9]{4}-[0-9]{2}-[0-9]{2}' "$f" && ok "$f has a dated entry" || bad "$f has no dated entry"

# Prompts and board are linked from ops/README.md
need_file ops/README.md
for t in prompts/planner.md prompts/builder.md prompts/reviewer.md prompts/reporter.md schedule.md board.md agent-log.md; do
  need_text ops/README.md "($t)"
done

[ $fail -eq 0 ] && echo "ALL CHECKS PASSED" || echo "CHECKS FAILED"
exit $fail
