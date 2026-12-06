# Arkaa HMS — Database Standard (PostgreSQL)

Status: **MANDATORY** for every migration in every service. Read `00-engineering-principles.md` first.

Goal: a schema a new engineer can read without a guide, that stays fast at tens of millions of rows, and that can prove who did what.

---

## 1. Platform baseline
- **PostgreSQL, current supported major** (same major in cloud and on-prem). Extensions allowed: `pgcrypto`, `pg_trgm`, `btree_gin`, `pg_stat_statements`, `citext`. Anything else needs an ADR.
- **One database (`arkaa`), one schema per service.** Each service connects with its **own role** that owns and can access only its schema.
- Encoding UTF-8, collation via ICU; server time zone `UTC`.

## 2. Schema & role layout

| Service | Schema | Owner role | App role |
|---|---|---|---|
| auth-service | `auth_service` | `auth_service_owner` | `auth_service_app` |
| configuration-service | `configuration_service` | `configuration_service_owner` | `configuration_service_app` |
| patient-service | `patient_service` | … | … |
| emr-service | `emr_service` | … | … |
| billing-service | `billing_service` | … | … |
| pharmacy-service | `pharmacy_service` | … | … |
| audit-service | `audit_service` | … | … |

- **Owner role** runs Flyway (DDL). **App role** has only `SELECT/INSERT/UPDATE/DELETE` on its own schema; no DDL, no access to other schemas, `BYPASSRLS` never granted.
- `search_path` set per role to its own schema only. Do not create anything in `public`; revoke `CREATE` on `public`.
- Read-only reporting role per schema for BI/replica use.

## 3. Naming conventions (all identifiers)

General: **lowercase `snake_case`**, ASCII, max 63 chars, **no quoted identifiers**, no reserved words (`user`, `order`, `group`, `references` → `app_user`, `medication_order`, …), no abbreviations except the approved list (`id`, `uhid`, `mrn`, `ip`, `op`, `opd`, `ipd`, `icd`, `loinc`, `gst`, `qty` is **not** approved — write `quantity`).

| Object | Rule | Example |
|---|---|---|
| Schema | `<service>_service` | `billing_service` |
| Table | **singular** noun, snake_case | `patient`, `encounter`, `invoice_line` |
| Master/reference table | `<noun>_master` | `auth_service.role_master`, `pharmacy_service.drug_master` |
| Global setting/indicator table | descriptive noun | `configuration_service.global_indicator` |
| Join table | `<table_a>_<table_b>` (alphabetical) | `permission_role` |
| History table | `<table>_history` | `prescription_history` |
| Primary key column | `id` | `id` |
| Foreign key column | `<referenced_table>_id` | `patient_id`, `encounter_id` |
| Boolean | `is_` / `has_` / `can_` prefix | `is_active`, `has_allergy` |
| Timestamp (instant) | `_at` suffix, `timestamptz` | `admitted_at` |
| Date (calendar) | `_date` / `_on` suffix, `date` | `birth_date`, `valid_until_date` |
| Amount | `_amount` + separate `currency_code` | `net_amount` |
| Count | `_count` | `refill_count` |
| Code from code system | `<thing>_code` + `<thing>_code_system` | `diagnosis_code`, `diagnosis_code_system` |
| JSON | `_json` suffix, `jsonb` only | `extension_json` |

### 3.1 Constraint & index names (always explicit — never let Postgres auto-name)
| Object | Pattern | Example |
|---|---|---|
| Primary key | `pk_<table>` | `pk_patient` |
| Foreign key | `fk_<table>__<referenced_table>` (add `__<column>` if multiple) | `fk_encounter__patient` |
| Unique | `uk_<table>__<cols>` | `uk_patient__tenant_id_uhid` |
| Check | `ck_<table>__<rule>` | `ck_invoice__net_amount_non_negative` |
| Index | `ix_<table>__<cols>` | `ix_encounter__tenant_id_patient_id_started_at` |
| Partial index | `ix_<table>__<cols>__<condition>` | `ix_bed__tenant_id_ward_id__available` |
| GIN/trigram | `gx_<table>__<col>` | `gx_patient__full_name_trgm` |
| Sequence | `sq_<table>__<column>` | `sq_invoice__invoice_number` |
| RLS policy | `rls_<table>__tenant_isolation` | `rls_patient__tenant_isolation` |
| Trigger / function | `tg_<table>__<purpose>` / `fn_<purpose>` | `tg_invoice__set_updated_at` |

## 4. Mandatory columns (every business table)

```sql
id            uuid         NOT NULL,                  -- UUIDv7, app-generated (client may generate offline)
tenant_id     uuid         NOT NULL,                  -- hospital/organisation
facility_id   uuid         NULL,                      -- branch/site where applicable (NOT NULL for clinical/financial tables)
-- business columns …
created_at    timestamptz  NOT NULL DEFAULT now(),
created_by    uuid         NOT NULL,                  -- user id (or system principal id)
updated_at    timestamptz  NOT NULL DEFAULT now(),
updated_by    uuid         NOT NULL,
version       bigint       NOT NULL DEFAULT 0,        -- optimistic lock, incremented on every update
deleted_at    timestamptz  NULL,                      -- soft delete
deleted_by    uuid         NULL,
CONSTRAINT pk_<table> PRIMARY KEY (id),
CONSTRAINT ck_<table>__deleted_consistency CHECK ((deleted_at IS NULL) = (deleted_by IS NULL))
```

Additional for **offline-syncable tables**:
```sql
client_created_at  timestamptz NULL,   -- device time when created offline (informational only)
source_device_id   uuid        NULL,   -- which device produced the record
sync_seq           bigint      NOT NULL DEFAULT nextval('<schema>.sq_change_seq')  -- monotonically increasing per schema; bumped on every write; drives /changes cursor
```
Index `ix_<table>__tenant_id_sync_seq` on every syncable table.

Rules:
- `updated_at`, `version`, `sync_seq` maintained by the application (JPA) **and** guarded by a trigger so manual SQL cannot skip them.
- `created_*` are immutable after insert (trigger rejects changes).
- Reference/master tables shared by all tenants use `tenant_id` = the platform tenant constant, never `NULL`.
- Append-only tables (`audit_service.access_event`, `outbox_event`, vitals readings) omit `updated_*`/`version`/`deleted_*` and are protected by `REVOKE UPDATE, DELETE`.

## 5. Data types (use exactly these)

| Data | Type | Never |
|---|---|---|
| IDs | `uuid` (v7) | `serial`/`bigserial` PKs, `varchar` ids |
| Instants | `timestamptz` | `timestamp` without tz, epoch ints |
| Calendar dates | `date` | `timestamptz` for DOB |
| Money | `numeric(19,4)` + `currency_code char(3)` | `money`, `float`, `double precision` |
| Clinical quantities/doses | `numeric(precision,scale)` + `unit_code` (UCUM) | `float` |
| Short text | `varchar(n)` with a real limit, or `text` + `CHECK (char_length(x) <= n)` | unbounded `varchar` for identifiers |
| Case-insensitive (email, username) | `citext` | `lower()` hacks |
| Enumerations | `varchar` + `CHECK (x IN (...))` for small stable sets; `<noun>_master` table for configurable lists | PostgreSQL `ENUM` types (painful to change) |
| Flexible extension data | `jsonb` (validated by app, indexed with GIN only if queried) | `json`, core columns hidden in JSON |
| Files/images | object storage key in `varchar` | `bytea` blobs in clinical tables |

- `NOT NULL` is the default. Every nullable column needs a reason.
- Defaults only for technical columns; business defaults live in the domain.
- Status columns paired with `<status>_at` timestamps for key transitions.

## 6. Keys, constraints & integrity
- **Every foreign key within a schema is declared** and indexed. `ON DELETE RESTRICT` default; never `CASCADE` on clinical or financial data.
- **No foreign keys across schemas.** Cross-service references store the ID only (e.g. `billing_service.invoice.patient_id`) and are validated via API/events.
- Business keys unique **per tenant**: `UNIQUE (tenant_id, uhid)`. With soft delete, use partial unique indexes: `... WHERE deleted_at IS NULL`.
- Human-readable numbers (UHID, invoice number, Rx number) generated by a per-tenant, per-facility, per-period counter table with row lock (gap-free where legally required) — not by global sequences.
- Domain invariants that are cheap to express in SQL are **also** expressed as `CHECK` constraints (non-negative amounts, valid date ranges, `discharged_at >= admitted_at`).

## 7. Multi-tenancy: Row-Level Security (mandatory on every tenant table)
```sql
ALTER TABLE patient_service.patient ENABLE ROW LEVEL SECURITY;
ALTER TABLE patient_service.patient FORCE  ROW LEVEL SECURITY;

CREATE POLICY rls_patient__tenant_isolation ON patient_service.patient
  USING      (tenant_id = current_setting('app.tenant_id')::uuid)
  WITH CHECK (tenant_id = current_setting('app.tenant_id')::uuid);
```
- The application sets `SET LOCAL app.tenant_id = '<uuid>'` at the start of every transaction. Missing setting = query error (fail closed).
- Migration lint fails if a table with `tenant_id` has no RLS policy.

## 8. Indexing standard
- Every index must be justified by a query. PR includes the query and `EXPLAIN (ANALYZE, BUFFERS)` on representative data.
- **Composite indexes lead with `tenant_id`**, then equality columns, then range/sort columns: `(tenant_id, patient_id, started_at DESC)`.
- Index every FK column (as part of a composite where possible).
- Use **partial indexes** for hot subsets: `WHERE deleted_at IS NULL`, `WHERE status = 'ACTIVE'`, `WHERE is_available`.
- Use **covering indexes** (`INCLUDE (...)`) for top list queries to get index-only scans.
- Patient search: `pg_trgm` GIN on normalised name; exact-match B-tree on phone, UHID, national ID hash.
- `jsonb` GIN only on columns actually queried (`jsonb_path_ops` where possible).
- **Create indexes `CONCURRENTLY`** on existing tables (in a separate, non-transactional migration).
- Review unused/duplicate indexes quarterly via `pg_stat_user_indexes`; too many indexes slow writes on busy tables.

## 9. Query & performance rules
- No `SELECT *` in application code. Select only needed columns.
- **Keyset pagination** for large tables: `WHERE (tenant_id = $1) AND (started_at, id) < ($2, $3) ORDER BY started_at DESC, id DESC LIMIT 50`. `OFFSET` only on small admin lists.
- No functions on indexed columns in `WHERE` (`lower(name) = …`) unless a matching expression index exists.
- No unbounded queries: every list query has a `LIMIT`.
- `statement_timeout` default 5 s for app roles; `idle_in_transaction_session_timeout` 30 s; `lock_timeout` 3 s for migrations.
- Hot-path query budget: p95 ≤ 20 ms at 10× expected production volume (load-test data set maintained in `arkaa-deploy`).
- `pg_stat_statements` enabled; top-20 queries reviewed per release.

### 9.1 Partitioning
Declarative range partitioning by month (or year) on `created_at`/`occurred_at` for high-volume append tables: `audit_service.access_event`, `*.outbox_event`, `emr_service.vital_sign_reading`, `*.idempotency_record`, integration message logs. Partitions created ahead by a scheduled job; retention via partition detach/drop, not `DELETE`.

## 10. Migrations (Flyway)
- Location: `src/main/resources/db/migration/<schema>/` in the owning service repo.
- File naming: `V<yyyyMMddHHmm>__<verb>_<object>.sql` — e.g. `V202612061530__create_table_patient.sql`, `V202612071010__add_column_patient_blood_group.sql`. Repeatable views/functions: `R__<name>.sql`.
- **Never edit an applied migration.** Fix forward.
- **Expand → migrate → contract** for zero-downtime changes:
  1. Add nullable column / new table (expand). 2. Deploy code writing both. 3. Backfill in batches. 4. Add `NOT NULL`/constraint (`NOT VALID` then `VALIDATE CONSTRAINT`). 5. Remove old column in a later release (contract).
- Forbidden in a single step on large tables: adding a `NOT NULL` column without default, changing column type, non-concurrent index creation, `ALTER TABLE ... SET NOT NULL` without a prior validated check.
- Every migration: table comment (`COMMENT ON TABLE`) and comments on non-obvious columns.
- Seed data: reference/master data via versioned migrations; demo/test data **never** in production migrations (separate `db/seed/<profile>`).
- CI runs all migrations from zero on an empty Postgres and on a copy of the previous release schema.

## 11. Auditing & history
- **Row audit**: mandatory columns (§4).
- **Change history** for clinical and financial tables: `<table>_history` (Envers-style: `id`, `revision_id`, `revision_type`, all columns, `changed_at`, `changed_by`) or a generic `audit_service` change log fed by events — chosen per service and documented.
- **Access audit**: `audit_service.access_event` (append-only, partitioned): `id, tenant_id, facility_id, occurred_at, user_id, role_code, patient_id, resource_type, resource_id, action (VIEW|PRINT|EXPORT|BREAK_GLASS), reason, client_ip, device_id, correlation_id, prev_hash, hash`.
- Hash chain (`hash = sha256(prev_hash || row)`) makes tampering detectable; verified by a nightly job.

## 12. Standard technical tables (per service schema)
| Table | Purpose |
|---|---|
| `outbox_event` | Transactional outbox (id, tenant_id, aggregate_type, aggregate_id, event_type, payload_jsonb, occurred_at, published_at) |
| `inbox_message` | Processed incoming event IDs for idempotent consumers |
| `idempotency_record` | API idempotency keys (backend §8) |
| `shedlock` / `job` | Scheduled job locks and async job status |
| `sync_tombstone` | Deleted IDs + `sync_seq` for offline delta sync |
| `flyway_schema_history` | Managed by Flyway |

## 13. Security & data protection
- TLS required (`hostssl` only in `pg_hba.conf`). SCRAM-SHA-256 passwords.
- Highly sensitive columns (national ID, certain diagnoses) encrypted at application level; store a keyed hash (`_hash` column) for exact-match search.
- PHI never copied into lower environments unmasked; masking scripts live in `arkaa-deploy`.
- Backups: daily full + continuous WAL archiving (PITR). On-prem: pgBackRest to local disk + off-site copy. **Restore tested monthly**; RPO ≤ 15 min, RTO ≤ 4 h (targets, adjust per contract).
- HA: streaming replica in cloud and for larger on-prem sites; read replica for reporting so reports never load the primary.

## 14. Example — reference table

```sql
CREATE TABLE patient_service.patient (
    id                 uuid          NOT NULL,
    tenant_id          uuid          NOT NULL,
    facility_id        uuid          NOT NULL,
    uhid               varchar(30)   NOT NULL,
    first_name         varchar(100)  NOT NULL,
    middle_name        varchar(100)  NULL,
    last_name          varchar(100)  NULL,
    full_name_search   text          NOT NULL,           -- normalised, maintained by app
    birth_date         date          NULL,
    is_birth_date_estimated boolean  NOT NULL DEFAULT false,
    gender_code        varchar(20)   NOT NULL,
    mobile_number      varchar(20)   NULL,
    national_id_hash   varchar(64)   NULL,
    status_code        varchar(20)   NOT NULL,
    client_created_at  timestamptz   NULL,
    source_device_id   uuid          NULL,
    sync_seq           bigint        NOT NULL DEFAULT nextval('patient_service.sq_change_seq'),
    created_at         timestamptz   NOT NULL DEFAULT now(),
    created_by         uuid          NOT NULL,
    updated_at         timestamptz   NOT NULL DEFAULT now(),
    updated_by         uuid          NOT NULL,
    version            bigint        NOT NULL DEFAULT 0,
    deleted_at         timestamptz   NULL,
    deleted_by         uuid          NULL,
    CONSTRAINT pk_patient PRIMARY KEY (id),
    CONSTRAINT ck_patient__gender_code CHECK (gender_code IN ('MALE','FEMALE','OTHER','UNKNOWN')),
    CONSTRAINT ck_patient__status_code CHECK (status_code IN ('ACTIVE','INACTIVE','MERGED','DECEASED')),
    CONSTRAINT ck_patient__deleted_consistency CHECK ((deleted_at IS NULL) = (deleted_by IS NULL))
);

COMMENT ON TABLE  patient_service.patient IS 'Registered patient demographics (one row per person per tenant).';
COMMENT ON COLUMN patient_service.patient.uhid IS 'Unique Health ID, tenant-scoped business key issued by the server.';

CREATE UNIQUE INDEX uk_patient__tenant_id_uhid
    ON patient_service.patient (tenant_id, uhid) WHERE deleted_at IS NULL;
CREATE INDEX ix_patient__tenant_id_mobile_number
    ON patient_service.patient (tenant_id, mobile_number) WHERE deleted_at IS NULL;
CREATE INDEX gx_patient__full_name_search_trgm
    ON patient_service.patient USING gin (full_name_search gin_trgm_ops);
CREATE INDEX ix_patient__tenant_id_sync_seq
    ON patient_service.patient (tenant_id, sync_seq);

ALTER TABLE patient_service.patient ENABLE ROW LEVEL SECURITY;
ALTER TABLE patient_service.patient FORCE  ROW LEVEL SECURITY;
CREATE POLICY rls_patient__tenant_isolation ON patient_service.patient
    USING (tenant_id = current_setting('app.tenant_id')::uuid)
    WITH CHECK (tenant_id = current_setting('app.tenant_id')::uuid);
```

## 15. Forbidden list (migration lint / review rejection)
- Tables without the mandatory columns, RLS policy, or `pk_` constraint.
- Auto-named constraints or indexes; quoted or mixed-case identifiers; plural table names.
- `serial` PKs; `timestamp` without time zone; `float`/`money` for amounts; PostgreSQL `ENUM` types.
- Cross-schema foreign keys, views or queries.
- `ON DELETE CASCADE` on clinical/financial data; hard deletes outside retention jobs.
- Editing applied migrations; blocking DDL on large tables; `CREATE INDEX` without `CONCURRENTLY` on existing tables.
- `SELECT *`, unbounded queries, `OFFSET` pagination on large tables.
- Objects in the `public` schema; app roles with DDL rights or `BYPASSRLS`.
- Unmasked production PHI outside production.
