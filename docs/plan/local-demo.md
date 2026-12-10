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
1. Docker Desktop (on Windows with the WSL 2 engine). 16 GB RAM recommended.
2. Git.

Nothing else: PostgreSQL, the JDK, Node.js, Maven and Make are not needed, because every part
builds and runs inside containers.

Clone the three repositories side by side, in your usual checkout folder (for example `~/arkaa`):
```
git clone https://github.com/Arkaa-Digital/arkaa-deploy.git
git clone https://github.com/Arkaa-Digital/arkaa-platform.git
git clone https://github.com/Arkaa-Digital/arkaa-web.git
```
Later, run `git pull` in each of the three folders to get the latest version.

## Run
In `arkaa-deploy`:

| | Windows (PowerShell) | Mac / Linux |
|---|---|---|
| Start | `.\scripts\demo.ps1 up` | `./scripts/demo.sh up` |
| Check | `.\scripts\demo.ps1 status` | `./scripts/demo.sh status` |
| Stop, keep data | `.\scripts\demo.ps1 down` | `./scripts/demo.sh down` |
| Delete all demo data | `.\scripts\demo.ps1 reset` | `./scripts/demo.sh reset` |

Open http://localhost:4200 and sign in as `tenant-admin` with password `dev-only-password`
(synthetic data only). `status` prints one PASS/FAIL line per container and per check: sign-in,
the session, the screen APIs and sign-out. The `Demo stack` workflow in arkaa-deploy runs the same
check every night from the latest main of each repository.

First run: the images build from source on an empty Docker cache. The nightly CI run (empty cache,
fast network) builds, starts and checks everything in about 5 minutes; on a laptop expect 10 to 20
minutes, depending on the network and CPU. Later starts take 1 to 2 minutes.

## What you can demo
| Screen | What it shows | Data |
|---|---|---|
| Sign-in and home | Keycloak sign-in, the shell with the signed-in user and tenant | Live services |
| Organisation | Organisation profile, facilities and structure | Local sample data |
| Users and roles | User list and role assignment | Local sample data |
| Settings and number series | Configuration settings and number series | Local sample data |
| Global indicators | Masters: global indicator values | Local sample data |
| Workflow | Library and text editor, run monitor, task inbox | Local sample data |
| Template | Screen loaded from the plug-in remote | Local sample data |

A screen moves to live services when its platform API merges and the web screen is wired to it
(WEB-005 to WEB-008); this table is updated in the same change.
