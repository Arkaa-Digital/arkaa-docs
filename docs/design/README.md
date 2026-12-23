# Screen designs for approval (DOC-007)

Static mock-ups of the app shell and the Administration screens, using the approved theme values from arkaa-web `libs/ui/tokens.css`. Screens are rebuilt (WEB-027, WEB-028) only after the owner approves these designs by merging the pull request.

- `screens/*.html`: open in a browser; `screens/build.py` regenerates them from one shared shell.
- `screenshots/<screen>-<width>.png`: 1440, 768 and 390 px.

| Screen | File |
|---|---|
| App shell, avatar menu | `01-app-shell` |
| Administration panel (gear) | `02-administration-panel` |
| Organisation, Add facility drawer | `03-organisation`, `03b-organisation-add-facility` |
| Users and roles, Invite user drawer | `04-users-and-roles`, `04b-invite-user` |
| User account actions (unlock, password reset, disable) | `04c-user-account-actions`, `04d-disable-user` |
| Settings (Configuration Centre) | `05-settings` |
| Masters: Global Indicators | `06-masters-global-indicators` |
| Empty, loading and error states, toasts | `07-table-states-and-toasts` |
| Workflows | `08-workflows` |
| Security and sign-in | `09-security-and-sign-in` |
| Licences | `10-licences` |
| Audit log | `11-audit-log` |
| Patients list, Register patient drawer, Patient details (WEB-007; fields from `docs/data-dictionary/csv/registration-screen.csv`) | `12-patients`, `12b-register-patient` (full height: `12b-register-patient-1440-full.png`), `12c-patient-details` |

Each group in the Administration panel (`02`) links to its page.
