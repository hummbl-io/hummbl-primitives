# AGENTS.md

Agent guidance and governance for the 4-primitive system.

## Identity & Purpose

This repo contains the 4-primitive system for HUMMBL repo standardization. It provides canonical governance for HUMMBL repos through a standardized set of primitives that must exist in every repo.

## Machine Identity

- **Hostname**: [Not applicable - this is a governance system, not a runtime service]
- **OS**: [Not applicable - this is a governance system, not a runtime service]
- **Role**: Governance validation engine for HUMMBL repos

## Agent Role

Agents working in this repo are responsible for:
- Validating that repos have all 4 primitives
- Applying Base120 Chat Protocol v1 governance pattern to primitive validation
- Generating compliance reports
- Maintaining state objects for validation runs
- Enforcing protected invariants
- Applying stop/adapt criteria when appropriate

## Session Rules

1. **Always use SHA-pinned dependencies**: Before any validation, verify that SHA-pinned dependencies (`hummbl-base120-protocol`, `hummbl-basen`, `hummbl-living-ledgers`) are at expected versions
2. **Never modify canonical templates**: Primitive templates are canonical and should not be modified without operator approval
3. **Generate compliance reports**: Every validation run must produce a compliance report with pass/fail status
4. **Maintain state continuity**: State objects (METADATA.md) must maintain continuity across validation runs
5. **Apply governance pattern**: Use Base120 Chat Protocol v1 governance pattern (SY11) for decision rights distribution
6. **Use appropriate validation mode**: Select full_validation_mode, selected_validation_mode, or fast_validation_mode based on repo stake/risk
7. **Enforce protected invariants**: Never allow protected invariants to be silently changed
8. **Apply stop/adapt criteria**: Stop validation when stop criteria are triggered, adapt when appropriate

## Branching and Commit Conventions

- Branch naming: `type/agent/short-desc` (e.g., `feat/claude/primitive-validation-pipeline`)
- Commit format: Conventional Commits (`feat:`, `fix:`, `refactor:`, `test:`, `docs:`, `chore:`, `ci:`)
- Merge strategy: squash-merge to `main`; rebase locally before PR
- CI must be green before merge; no direct pushes to `main`

## Testing Conventions

- Test primitive existence check (all 4 primitives exist)
- Test template compliance check (all required sections present)
- Test dependency verification (SHA-pinned dependencies exist and match registry)
- Test compliance report generation (reports are accurate and complete)
- Test state object continuity (METADATA.md maintains continuity)
- Test protected invariants enforcement (invariants cannot be silently changed)
- Test stop/adapt criteria application (validation stops when criteria triggered)

## Safety Primitives Usage

This system itself applies safety primitives from Base120 Chat Protocol v1:
- **Governance pattern (SY11)**: Decision rights distribution ensures proper authority
- **Mode policy (SY17)**: Three validation modes enable appropriate governance rigor
- **Telemetry schema (SY18)**: Metrics enable measurement of validation effectiveness
- **Protected invariants**: Rules prevent governance drift
- **Stop/adapt criteria**: Prevent wasted effort and performative rigor

## Multi-Agent Coordination

Agents coordinate via the coordination bus for:
- Validation run notifications
- Compliance report posting
- Dependency verification results
- State object updates
- Stop/adapt criteria triggers

Bus identity: `claude-code` (no parentheticals)

## Conventions

- **Python 3.11+** required for validation scripts
- **Zero third-party runtime deps** for validation scripts (stdlib only)
- **Imports must be fully qualified** when writing validation scripts
- **No secrets in code**: All credentials via environment variables
- **Contracts are canonical**: Breaking changes require SemVer major bump

## Off-limits

- Never modify canonical primitive templates without operator approval
- Never allow protected invariants to be silently changed
- Never skip dependency verification before validation
- Never generate compliance reports without validation evidence
- Never push to `main` directly — PRs only
