#!/usr/bin/env bash
# Checks the DOC-002 acceptance criteria. Run from the repo root: scripts/check-conventions.sh
# Exit code 0 = all checks pass. Safe to wire into CI later (CI config is not changed by this story).
set -u
fail=0
ok()   { echo "ok   $1"; }
bad()  { echo "FAIL $1"; fail=1; }
need_file() { [ -s "$1" ] && ok "$1 exists" || bad "$1 missing or empty"; }
need_text() { grep -qiF -- "$2" "$1" 2>/dev/null && ok "$1 mentions '$2'" || bad "$1 does not mention '$2'"; }

# AC1: coding conventions from guide section 12
f=conventions/coding.md
need_file "$f"
for t in "Package layout" "domain/" "application/" "adapter/in/web" "-api" "Naming" "API" "RFC 9457" \
         "Idempotency-Key" "cursor" "If-Match" "Events" ".v1" "eventId" "asyncapi.yaml" "Database" \
         "service" "_master" "_map" "UUID v7" "row-level security" "NUMERIC(14,2)" "TIMESTAMPTZ" \
         "Flyway" "forward-only" "ArchUnit" "Shared kernel"; do need_text "$f" "$t"; done

# AC2: story template and PR template with checklist
f=conventions/story-template.md
need_file "$f"
for t in "Goal" "Acceptance criteria" "Depends on" "Definition of done" "squad:" "approval:pramod" "status:"; do need_text "$f" "$t"; done
for f in conventions/pull-request-template.md .github/pull_request_template.md; do
  need_file "$f"
  for t in "Closes #" "Checklist" "- [ ]" "Demo steps"; do need_text "$f" "$t"; done
done
cmp -s conventions/pull-request-template.md .github/pull_request_template.md \
  && ok "PR template in .github matches conventions copy" \
  || bad ".github/pull_request_template.md differs from conventions/pull-request-template.md"

# AC3: definition of done
f=conventions/definition-of-done.md
need_file "$f"
for t in "CI" "Tests" "context.md" "run-log.md" "needs-human" "Demo steps" "review"; do need_text "$f" "$t"; done

# AC4: CONTRIBUTING.md template kept in sync with the copy in this repo
need_file conventions/CONTRIBUTING.template.md
cmp -s conventions/CONTRIBUTING.template.md CONTRIBUTING.md \
  && ok "CONTRIBUTING.md matches conventions/CONTRIBUTING.template.md" \
  || bad "CONTRIBUTING.md differs from conventions/CONTRIBUTING.template.md"

# Every relative markdown link under conventions/ resolves
for md in conventions/*.md; do
  grep -oE '\]\([^)#:]+\)' "$md" | sed -E 's/^\]\((.*)\)$/\1/' | while read -r link; do
    [ -e "$(dirname "$md")/$link" ] || { echo "FAIL $md links to missing $link"; exit 1; }
  done || fail=1
done

[ $fail -eq 0 ] && echo "ALL CHECKS PASSED" || echo "CHECKS FAILED"
exit $fail
