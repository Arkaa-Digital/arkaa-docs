# 17. Deployment, DevOps, observability, offline

Every environment is declared in Git and applied by Argo CD; a release is a version bump in a customer manifest, and a rollback is a revert.

### 17.1 Pipeline per module repo

1.  Pull request: format and lint, unit tests, ArchUnit boundaries, contract tests against published contracts of its dependencies, migration dry run on a fresh PostgreSQL, dependency and secret scan. Merge blocked on any failure.

2.  Merge to main: build artifacts and image, tag with semantic version, publish -api to the Maven registry and the UI remote to the npm registry, sign the image.

3.  Integration environment: Argo CD deploys the new version into a reference Standard SaaS stack with all modules; end-to-end smoke tests of the three flows in section 14.

4.  Customer rollout: manifest bump per customer ring (internal → pilot customers → all), with health checks and automatic rollback.

### 17.2 Runtime standards

- Health: /actuator/health/liveness and /readiness; graceful shutdown; HPA on CPU and request latency in Kubernetes.

- Observability: OpenTelemetry auto-instrumentation; trace id in every log line and in error responses shown to users ("quote this code to support"); dashboards per module: rate, errors, duration, queue lag, outbox backlog.

- SLOs (Standard SaaS): 99.9% monthly availability for OPD, IPD, Billing and Pharmacy paths; p95 under 500 ms for worklists and patient search.

- Backups: PostgreSQL point-in-time recovery (7 to 35 days by plan), daily snapshots copied to a second region; quarterly restore drill with evidence.

- Data residency: Indian tenants hosted in Indian cloud regions; on-premise option for government and large groups.

### 17.3 Edge node for poor connectivity

- The facility server runs the Compact profile and is the only writer for that facility's data.

- PostgreSQL logical replication streams changes to the cloud replica when the link is up; queued changes catch up after outages.

- Cloud uses the replica for reports, backups, ABDM and patient portal reads. Writes from cloud-only channels (online booking, portal payments) go to the edge through a queued command inbox, processed in order when the link returns.

- No two-way merge of clinical records, so no conflicts to resolve. If the edge server fails, a standby image restores from the cloud replica.

- Hardware baseline: 8-core server, 32 GB RAM, mirrored SSDs, UPS, wired broadband plus 4G failover.

