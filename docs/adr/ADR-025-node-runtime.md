# ADR-025: Node.js runtime for web builds

- Status: Accepted (2026-12-05)
- Deciders: Pramod (Arkaa Digital)

## Context
The squad beta build environment ships Node.js 24 with npm 11. The plan had named Node 22.

## Decision
Use Node.js 24 LTS for arkaa-web and any Node tooling, with pnpm enabled through corepack. CI pins the same major version.

## Options considered and rejected
Node 22 LTS: would need a custom install in build environments for no functional gain.

## Why
Node 24 is the active LTS line and is supported by Angular 20+ and Next.js 15+; matching the build environment avoids "works in CI, fails in contributor" drift.

## Consequences
WEB-001 and DEP-002 set `engines.node >=24` and CI `node-version: 24`.
