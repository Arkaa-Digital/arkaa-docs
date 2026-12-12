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
1. Docker Desktop (on Windows with the WSL 2 backend); 16 GB RAM recommended.
2. Git.

Nothing else: PostgreSQL, the JDK, Maven, Node.js and the web build all run inside containers, and
Windows does not need Make.

Clone the three repositories as sibling folders (the demo builds the platform and web images from them):
```
mkdir arkaa && cd arkaa
git clone https://github.com/Arkaa-Digital/arkaa-deploy.git
git clone https://github.com/Arkaa-Digital/arkaa-platform.git
git clone https://github.com/Arkaa-Digital/arkaa-web.git
```
Later, run `git pull` in each of the three folders to get the latest version.

## Run
| Step | Windows (PowerShell) | Mac or Linux |
|---|---|---|
| Start | `.\scripts\demo.ps1 up` | `./scripts/demo.sh up` |
| Check | `.\scripts\demo.ps1 status` | `./scripts/demo.sh status` |
| Stop, keep data | `.\scripts\demo.ps1 down` | `./scripts/demo.sh down` |
| Start from scratch | `.\scripts\demo.ps1 reset` | `./scripts/demo.sh reset` |

Run the commands inside `arkaa-deploy`. `make demo`, `make demo-check`, `make demo-down` and
`make demo-reset` do the same where Make is installed.

Open http://localhost:4200 and sign in as `tenant-admin` with password `dev-only-password`. The
realm also has `doctor`, `front-office` and the other role users, but only `tenant-admin` has a demo
session for now: the others sign in and then see no workspace (`GET /api/v1/me` answers 403) until
the identity work (CORE-007, WEB-005) gives them one. All data is synthetic.

The sign-in pages are Arkaa-branded (ADR-029). "Forgot password?" sends the reset e-mail to Mailpit
at http://localhost:8025. Five wrong passwords lock an account for 15 minutes, `tenant-admin` included.
To unlock it sooner, open the login server console at http://localhost:8080/admin, sign in with the
`KC_BOOTSTRAP_ADMIN_USERNAME` and `KC_BOOTSTRAP_ADMIN_PASSWORD` values from `arkaa-deploy/.env`,
choose the `arkaa-dev` realm, then Users, the user, and switch off "Temporarily locked"; `reset`
also clears every lock but removes all demo data. A demo started before DEP-016 keeps the old
sign-in pages: run `reset` once, then `up`.

First run on an empty Docker cache: the images are downloaded and built, about 5 minutes in CI and
10 to 20 minutes on a laptop depending on the network.

`status` prints one PASS or FAIL line per container and per check (web shell, sign-in, session
`GET /api/v1/me`, screen APIs, sign-out). The `Demo stack` workflow in arkaa-deploy runs the same
check nightly and on demand from the latest main of the three repositories.

## What you can demo
| Screen | Menu | What it shows | Data |
|---|---|---|---|
| Sign-in and home | Home | Sign-in through the identity service, user name, tenant and facility from the session | Live (`GET /api/v1/me`) |
| Organisation | Organisation | Tenant profile and facilities | Local sample data until WEB-005 |
| Users and roles | Users and roles | User list with roles | Local sample data until WEB-005 |
| Settings | Settings | Configuration centre by module | Local sample data until WEB-006 |
| Masters | Masters | Global indicators and their values | Local sample data until WEB-006 |

The demo user sees the screens its session grants. Departments, wards and beds, roles and
permissions, number series, workflows, run monitor, my tasks and registration are built and appear
once the platform grants their permissions (WEB-005 to WEB-008, CORE-007, CORE-017). The demo seed
data (tenant, two facilities, number series) is loaded by `up` and used by the screens as they move
to the live services.
