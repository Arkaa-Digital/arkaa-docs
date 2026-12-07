# Local demo (no cloud cost)

Goal: run Arkaa on your own laptop and click through what is built. No hosting budget needed.

## When it is ready
The first clickable demo is ready when these four stories are merged:

| Story | Purpose | Tracking |
|---|---|---|
| DEP-006 | Sign-in client in the development realm | Arkaa-Digital/arkaa-deploy#9 |
| CORE-034 | Session endpoint `GET /api/v1/me` | Arkaa-Digital/arkaa-platform#58 |
| WEB-023 | Working sign-in on the local stack | Arkaa-Digital/arkaa-web#48 |
| DEP-014 | `make demo` on a laptop | Arkaa-Digital/arkaa-deploy#26 |

The live status of each story is on its tracking issue (open or closed, `status:` label); this guide keeps no status snapshot.

That is the Phase 0 exit demo: sign in, home screen in the approved white theme, configuration, users, global indicators and workflow library screens. Acceptance criteria and approval labels are on each tracking issue; the daily report shows their status.

## Prerequisites (one-time setup)
1. Docker Desktop (on Windows with the WSL 2 backend).
2. Git.
3. Node.js 24.
4. Temurin JDK 25.
5. 16 GB RAM recommended.

Then, in your usual checkout folder (for example `~/arkaa`), run `git pull` in `arkaa-deploy`, `arkaa-platform` and `arkaa-web`.

## Run (planned commands, delivered by DEP-014; not yet verified)
```
cd arkaa-deploy
make demo        # starts PostgreSQL, Keycloak, MinIO, Valkey, Mailpit, the platform app and the web shell with demo data
```
Open http://localhost:4200 and sign in with the demo user printed by `make demo`.
Stop with `make demo-down`; reset all demo data with `make demo-reset`.
This section is marked verified once DEP-014 merges with its smoke test.
