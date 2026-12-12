# ADR-029: Sign-in stays on the bundled login server, fully Arkaa-branded

- Status: Accepted (2026-12-12)
- Deciders: Pramod (Arkaa Digital)
- Refines: [ADR-009](ADR-009-identity.md) (identity stays on Keycloak)

## Context
ADR-009 puts identity on Keycloak. Its default pages show the server's own name and look, so users
leave the product at the most visible moment: signing in, resetting a password, entering a one-time
code. Hospitals also ask for single sign-on with their own directory, and very small installs may
want the fewest moving parts.

## Decision
- Sign-in, password reset, update password (first sign-in with a temporary password), one-time code,
  locked account, error and signed-out pages stay on the bundled login server, with an Arkaa theme:
  Arkaa logo and colours (WEB-024 tokens), Inter, page title "Arkaa", no server name or "Powered by"
  text anywhere. Password e-mails use the same brand.
- The theme lives in arkaa-deploy (`compose/keycloak/themes/arkaa`); the compose stack mounts it and
  the Helm charts mount the same folder.
- Security defaults, documented and adjustable later from Settings: password at least 10 characters
  with letters and digits, not equal to the username; lockout for 15 minutes after 5 failed attempts,
  and the page says so in plain words; reset link valid 30 minutes; session idle timeout 30 minutes
  (same as the shell); remember-me off.
- Single sign-on (hospital directory or another identity provider) is a per-tenant setting
  (CORE-035, WEB-025), brokered by the same login server, so the user still sees Arkaa pages.
- An own database login inside the platform is a later option for very small installs only; it
  needs its own ADR.

## Options considered and rejected
- Default login server pages: show a third-party product to every user.
- Own sign-in screens in the web shell posting passwords to the platform: password handling,
  lockout, reset and MFA become security code we would write ourselves (against ADR-009), and
  single sign-on would need a second path.
- Replacing the login server with a hosted identity service: does not fit on-premise installs and
  reverses ADR-009.

## Why
Users only ever see Arkaa, while password storage, lockout, reset tokens, MFA and federation stay in
a maintained identity server.

## Consequences
- Every login server upgrade re-checks the theme: the page frame copies the parent theme's required
  scripts. The Demo stack workflow signs in through the themed pages, checks lockout, the reset
  e-mail and the update-password page, and keeps screenshots at 360, 768 and 1440 px.
- Saying "this account is locked" tells a caller that the account exists. The owner accepted this
  for clear wording; the lock itself still limits guessing to 5 attempts per 15 minutes.
- Demo accounts keep their documented dummy password (imported as stored hashes); every password
  set or changed must meet the policy.
- Changing this decision needs a new ADR that supersedes this one, raised as a pull request.
