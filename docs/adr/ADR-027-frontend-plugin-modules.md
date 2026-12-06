# ADR-027: Web modules are separately deployable plug-ins that follow the frontend standard internally

- Status: Accepted (2026-12-06)
- Deciders: Pramod (Arkaa Digital)
- Refines: `docs/standards/01-frontend-angular.md` §2

## Context
A hospital buys core plus selected modules (principle 4: modular by customer). The web shell already loads each licensed module as a separately built plug-in (native federation) after sign-in. The frontend standard describes one application with lazy-loaded feature folders.

## Decision
Keep the shell plus plug-in model. Inside the shell and inside every plug-in, the code follows the frontend standard exactly: `core/`, `shared/`, `features/<domain>/{data-access,feature-*,ui,util}`, the dependency rules in §2.1, signals, zoneless, OnPush, SignalStore, typed forms, interceptors, offline repository and outbox.

## Rules
- `core/` (auth, config, http, offline, sync, errors, layout) and `shared/ui` (design system) live in the shell workspace and are shared with plug-ins as versioned libraries, never copied.
- A plug-in never imports another plug-in; cross-module needs go through published facades or routing.
- Each plug-in has its own bundle budget (lazy chunk ≤ 150 KB) and is only downloaded when licensed and permitted (`canMatch`).

## Consequences
Removing or adding a module is a configuration change, not a rebuild. Builds and budgets are measured per plug-in.
