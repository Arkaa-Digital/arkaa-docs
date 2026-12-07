# Local demo (no cloud cost)

Goal: run Arkaa on your own laptop and click through what is built. No hosting budget needed.

## When it is ready
The first clickable demo is ready when these three are merged: DEP-006 (sign-in client, done), CORE-034 (`/api/v1/me`), WEB-023 (working sign-in) and DEP-014 (`make demo`). That is the Phase 0 exit demo: sign in, home screen in the approved white theme, configuration, users, global indicators and workflow library screens. The daily report shows the status of these four.

## One-time setup (Windows laptop)
1. Install Docker Desktop (WSL 2 backend), Git, Node.js 24 and Temurin JDK 25. 16 GB RAM recommended.
2. In `C:\Users\PramodKP\Documents\PP\AA`: `git pull` in `arkaa-deploy`, `arkaa-platform` and `arkaa-web`.

## Run
```
cd arkaa-deploy
make demo        # starts PostgreSQL, Keycloak, MinIO, Valkey, Mailpit, the platform app and the web shell with demo data
```
Open http://localhost:4200 and sign in with the demo user printed by `make demo`.
Stop with `make demo-down`; reset all demo data with `make demo-reset`.
