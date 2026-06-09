# CLAUDE.md

Guidance for Claude Code when working in this repository.

## Project

**hummbl-primitives** -- 4-primitive system with SHA-pinned dependencies for repo standardization. Applies Base120 Chat Protocol v1 governance pattern to primitive validation, providing canonical governance for HUMMBL repos.

## Purpose

The 4-primitive system provides canonical governance for HUMMBL repos through a standardized set of primitives that must exist in every repo. This system applies the Base120 Chat Protocol v1 governance pattern to primitive validation, ensuring consistent governance across the HUMMBL fleet.

## The 4 Primitives

### 1. README.md
**Purpose**: Repo documentation and entry point
**Required sections**:
- Repo purpose and scope
- Installation and setup instructions
- Usage examples
- Contributing guidelines
- License information
- Attribution section (if applicable)

### 2. LICENSE
**Purpose**: Legal terms for the repo
**Requirements**:
- Clear license specification
- Copyright notice
- License text or reference
- Attribution requirements (if applicable)

### 3. VERSION
**Purpose**: Semantic version tracking
**Requirements**:
- Semantic version format (MAJOR.MINOR.PATCH)
- Version history tracking
- Breaking change documentation

### 4. METADATA.md
**Purpose**: Repo metadata and governance state
**Requirements**:
- Repo identity and purpose
- Dependency specifications (SHA-pinned)
- Compliance status
- State continuity tracking

## Key Conventions

- **SHA-pinned dependencies**: All dependencies must be SHA-pinned
- **Base120 Chat Protocol v1**: Apply governance pattern (SY11) for decision rights distribution
- **Validation modes**: Three modes (full_validation_mode, selected_validation_mode, fast_validation_mode)
- **Protected invariants**: Rules prevent governance drift
- **Stop/adapt criteria**: Prevent wasted effort and performative rigor

## Agent Role

Agents working in this repository are responsible for:
- Validating that repos have all 4 primitives
- Applying Base120 Chat Protocol v1 governance pattern to primitive validation
- Generating compliance reports
- Maintaining state objects for validation runs
- Enforcing protected invariants
- Applying stop/adapt criteria when appropriate

## Branching and Commit Conventions

- Branch naming: `type/agent/short-desc` (e.g., `feat/claude/primitive-validation-pipeline`)
- Commit format: Conventional Commits (`feat:`, `fix:`, `refactor:`, `test:`, `docs:`, `chore:`, `ci:`)
- Merge strategy: squash-merge to `main`; rebase locally before PR
- CI must be green before merge; no direct pushes to `main`

## Off-limits

- Never modify canonical primitive templates without operator approval
- Never allow protected invariants to be silently changed
- Never skip dependency verification before validation
- Never push to `main` directly — PRs only
