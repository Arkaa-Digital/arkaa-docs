# Board automation rules

Status lives in **GitHub issue labels**. The labels are the board. Scheduled sessions can use only the GitHub REST API (`gh api repos/Arkaa-Digital/<repo>/...`); GraphQL and the Projects board are not available to them. A person may mirror labels onto a Projects board, but the labels win when the two disagree.

## Where issues live

- One issue per story, in the repo named in the story file's `repo:` field (backlog/phase-0/<ID>.md).
- Issue title = `<ID> <title>`. A story ID maps to its issue by **title prefix**, searched across all five repos: arkaa-docs, arkaa-platform, arkaa-web, arkaa-deploy, arkaa-module-template.
- The issue body has a line `**Depends on:** ID, ID` (or `none`).

## Labels

| Label | Meaning |
|---|---|
| `squad:alpha` | Workstream alpha: web, docs and operations (arkaa-web, arkaa-docs) |
| `squad:beta` | Workstream beta: Java platform (arkaa-platform, arkaa-deploy, arkaa-module-template) |
| `status:blocked` | Waiting on dependencies, a human answer, or a repeated CI failure |
| `status:ready` | All dependencies closed, no open question. Can be taken |
| `status:in-progress` | A session has taken it |
| `status:review` | PR open, waiting for review or merge |
| `needs-human` | A clinical, financial or security question is open in the issue. Blocks promotion and merge |
| `approval:pramod` | Pramod must approve the result. Blocks promotion and merge, the same as `needs-human` |
| `auto-merge-ok` (PR label) | Builder says the PR may be merged once green and reviewed. Never on a PR whose issue has `needs-human` or `approval:pramod` |
| `type:*`, `size:*`, `phase-*` | Classification only; no automation reads them except `size:L` (split before build) |

Exactly one `squad:*` and one `status:*` label per open issue. A closed issue has no `status:*` label.

## Transitions

Work is claimed and moved with labels only. Issue comments are used only to ask a `needs-human` question or to record a blocker's error.

| From → to | When | Who |
|---|---|---|
| blocked → ready | Every ID in "Depends on" is a closed issue, and the issue has neither `needs-human` nor `approval:pramod` | Planner (any scheduled session may do it) |
| ready → in-progress | Session takes the lowest-ID ready issue for its squad | Builder |
| in-progress → review | PR opened with `Closes #n` | Builder |
| in-progress → blocked + needs-human | Clinical, financial or security question; question written in the issue | Builder |
| in-progress → blocked | Two red CI runs with the same cause; error pasted in the issue | Builder |
| review → closed | PR merged (GitHub closes the issue via `Closes #n`); remove `status:review` | Reviewer or Pramod |
| `needs-human` / `approval:pramod` removed | Pramod answers or approves and removes the label | Pramod only |

## Merge rules

- A PR is merged with squash only when: CI is green (or the repo has no CI yet), it was reviewed by a session or person other than the one that opened the PR, and P0/P1 review findings are resolved.
- `approval:pramod` or `needs-human` on the issue blocks merge; those PRs are merged by Pramod.
- A session never merges a PR it opened, even docs-only.

## REST recipes (owner `Arkaa-Digital`)

```bash
R=repos/Arkaa-Digital/arkaa-docs
gh api "$R/issues?state=open&labels=status:ready,squad:alpha&per_page=100"   # ready queue for a squad
gh api -X DELETE $R/issues/3/labels/status:ready                             # remove a status
gh api $R/issues/3/labels -f 'labels[]=status:in-progress'                   # claim (labels only)
gh api $R/pulls -f title='OPS-001 ...' -f head=story/OPS-001-x -f base=main -F body=@body.md
gh api -X PUT $R/pulls/7/merge -f merge_method=squash
```

When testing a label with `gh api --jq`, use `[.labels[].name] | any(. == "needs-human" or . == "approval:pramod")` (prints `true`/`false`). Do not use `index(...)`: under gh's built-in jq it prints an empty string, not `null`, when the label is missing, so a `= null` test treats every issue as blocked.

Every job is idempotent: re-running it after a cut-off must not double-label or open a second PR for the same story. Check before you write.
