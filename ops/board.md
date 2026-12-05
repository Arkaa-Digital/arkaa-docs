# Board automation rules

Status lives in **GitHub issue labels**. The labels are the board. Claude cloud sessions can use only the GitHub REST API (`gh api repos/Arkaa-Digital/<repo>/...`); GraphQL and the Projects board are not available to them. Humans or Codex may mirror labels onto a Projects board, but the labels win when the two disagree.

## Where issues live

- One issue per story, in the repo named in the story file's `repo:` field (backlog/phase-0/<ID>.md).
- Issue title = `<ID> <title>`. A story ID maps to its issue by **title prefix**, searched across all five repos: arkaa-docs, arkaa-platform, arkaa-web, arkaa-deploy, arkaa-module-template.
- The issue body has a line `**Depends on:** ID, ID` (or `none`).

## Labels

| Label | Meaning |
|---|---|
| `lane:claude` / `lane:codex` | Which agent builds it. Exactly one per issue |
| `status:blocked` | Waiting on dependencies, a human answer, or a repeated CI failure |
| `status:ready` | All dependencies closed, no open question. Can be taken |
| `status:in-progress` | An agent has taken it (comment "taken by <agent> <date>") |
| `status:review` | PR open, waiting for review or merge |
| `needs-human` | Pramod must answer a question or approve. Blocks promotion and auto-merge |
| `auto-merge-ok` (PR label) | Builder says the PR may be merged once green and reviewed. Never on a PR whose issue has `needs-human` |
| `type:*`, `size:*`, `phase-*` | Classification only; no automation reads them except `size:L` (split before build) |

Exactly one `status:*` label at a time. A closed issue has no `status:*` label.

## Transitions

| From → to | When | Who |
|---|---|---|
| blocked → ready | Every ID in "Depends on" is a closed issue, and the issue has no `needs-human` | Planner (any agent run may do it) |
| ready → in-progress | Agent takes the lowest-ID ready issue in its lane | Builder (Claude) or Codex |
| in-progress → review | PR opened with `Closes #n` | Builder |
| in-progress → blocked + needs-human | Clinical, financial or security question; question written in the issue | Builder |
| in-progress → blocked | Two red CI runs with the same cause; error pasted in the issue | Builder |
| review → closed | PR merged (GitHub closes the issue via `Closes #n`); remove `status:review` | Reviewer or human |
| any → `needs-human` removed | Pramod answers in the issue and removes the label | Pramod only |

## Merge rules

- A PR is merged with squash only when: CI is green (or the repo has no CI yet), its issue has no `needs-human`, and it was reviewed by the agent that did **not** build it (Codex reviews Claude, Claude reviews Codex). Codex P0/P1 findings block merge.
- An agent never merges its own PR, even docs-only.
- `needs-human` PRs are merged by Pramod.

## REST recipes (owner `Arkaa-Digital`)

```bash
R=repos/Arkaa-Digital/arkaa-docs
gh api "$R/issues?state=open&labels=status:ready,lane:claude&per_page=100"   # ready queue
gh api -X DELETE $R/issues/3/labels/status:blocked                           # remove a status
gh api $R/issues/3/labels -f 'labels[]=status:ready'                         # add a status
gh api $R/issues/3/comments -f body='taken by Claude 2026-12-05'
gh api $R/pulls -f title='OPS-001 ...' -f head=story/OPS-001-x -f base=main -F body=@body.md
gh api -X PUT $R/pulls/7/merge -f merge_method=squash
```

When testing a label with `gh api --jq`, use `[.labels[].name] | any(. == "needs-human")` (prints `true`/`false`). Do not use `index("needs-human")`: under gh's built-in jq it prints an empty string, not `null`, when the label is missing, so a `= null` test treats every issue as needs-human.

Every job is idempotent: re-running it after a cut-off must not double-label, double-comment or open a second PR for the same story. Check before you write.
