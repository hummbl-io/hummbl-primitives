# The 4-Primitive System

## Overview

The 4-primitive system is the canonical governance standard for all HUMMBL repos. Every HUMMBL repo must contain exactly 4 primitives in a specific order. This system provides:

- **Standardization**: Consistent structure across all HUMMBL repos
- **Governance**: Base120 Chat Protocol v1 governance pattern applied to repo validation
- **Traceability**: SHA-pinned dependencies to foundational repos
- **Compliance**: Automated validation and compliance reporting

## The 4 Primitives

### 1. README.md
**Purpose**: Repo identity, purpose, and entry point
**Required sections**:
- Title and brief description
- Purpose statement
- Dependencies (with SHA pins)
- Usage instructions
- License information
- Attribution (DeepSeek AI, academic foundations, HUMMBL, third-party)

### 2. LICENSE
**Purpose**: Legal framework for the repo
**Options**:
- HUMMBL Research Institute proprietary (default for HUMMBL governance IP)
- Apache 2.0 (for open-source distribution)
- Other OSI-approved licenses (with operator approval)

### 3. VERSION
**Purpose**: Semantic versioning tracking
**Format**: `MAJOR.MINOR.PATCH` (e.g., `1.0.0`)
**Rules**:
- MAJOR: Breaking changes to governance structure
- MINOR: Backward-compatible additions
- PATCH: Backward-compatible bug fixes

### 4. AGENTS.md
**Purpose**: Agent guidance and governance
**Required sections**:
- Identity & purpose
- Machine identity
- Agent role
- Session rules
- Branching and commit conventions
- Testing conventions
- Safety primitives usage
- Multi-agent coordination
- Conventions
- Off-limits

## SHA-Pinned Dependencies

The 4-primitive system depends on three foundational repos. Dependencies are SHA-pinned to ensure governance continuity:

### hummbl-base120-protocol
- **Purpose**: Base120 Chat Protocol v1 governance components
- **Current version**: 1.0.0
- **SHA**: [To be set after initial commit]
- **Provides**: SY11 governance pattern, SY17 mode policy, SY18 telemetry schema, state object schema, protected invariants

### hummbl-basen
- **Purpose**: BaseN transformation schema and validation
- **Current version**: 1.0.0
- **SHA**: [To be set after initial commit]
- **Provides**: BaseN transformation schema, Base-N subset, transformation registry, validation system

### hummbl-living-ledgers
- **Purpose**: Governance component registry and templates
- **Current version**: 1.0.0
- **SHA**: [To be set after initial commit]
- **Provides**: Governance component schema, attribution templates, living ledger templates

## Validation Pipeline

The validation pipeline operates in 4 phases:

### Phase 1: Primitive Existence Check
- Verify all 4 primitives exist
- Verify canonical order (README.md, LICENSE, VERSION, AGENTS.md)
- Verify exact codes and names match canon

### Phase 2: Template Compliance Check
- Verify README.md has all required sections
- Verify LICENSE is valid (HUMMBL proprietary or OSI-approved)
- Verify VERSION follows SemVer format
- Verify AGENTS.md has all required sections

### Phase 3: Dependency Verification
- Verify SHA-pinned dependencies exist in registry
- Verify SHA values match expected versions
- Verify dependency repos are accessible

### Phase 4: Compliance Report Generation
- Generate compliance report with pass/fail status
- Report canonical mismatches
- Report missing sections
- Report dependency verification results
- Post compliance report to coordination bus

## Mode Policy (SY17)

Three validation modes enable appropriate governance rigor:

### full_validation_mode
- **Use for**: High-stakes repos, governance infrastructure, public-facing repos
- **Phases**: All 4 phases
- **Rigor**: Maximum
- **Stop criteria**: All stop criteria enforced

### selected_validation_mode
- **Use for**: Standard HUMMBL repos, experimental repos
- **Phases**: Phases 1-3 (skip compliance report generation)
- **Rigor**: Standard
- **Stop criteria**: Critical stop criteria enforced

### fast_validation_mode
- **Use for**: Smoke tests, CI pipelines, rapid iteration
- **Phases**: Phase 1 only (primitive existence check)
- **Rigor**: Minimum
- **Stop criteria**: Only critical stop criteria enforced

## Protected Invariants

The following invariants are protected and cannot be silently changed:

1. **canonical_order**: 4 primitives must exist in order
2. **exact_codes_and_names**: Primitive names must match canon
3. **target_object_clarity**: Repo type must be clear
4. **user_approval_at_phase_gates**: Operator must approve validation
5. **state_continuity**: METADATA.md must maintain continuity
6. **distinction_between_HUMMBL_canon_and_assistant_interpretation**: Canon vs. interpretation
7. **no_generic_model_substitution**: No generic primitive templates
8. **useful_density**: Validation must be useful, not performative
9. **artifact_producing_model_application**: Validation must produce artifacts

## Stop/Adapt Criteria

Validation stops when:

1. **canonical_names_are_wrong**: Primitive names don't match canon
2. **output_becomes_too_verbose_to_use**: Validation output too long
3. **model_applications_become_generic**: Validation becomes generic
4. **target_object_drifts_without_permission**: Repo type changes without approval
5. **phase_produces_no_operational_value**: Validation phase produces no value
6. **user_redirects_target**: Operator changes validation target
7. **transcript_aesthetics_overtake_decision_utility**: Form over function
8. **uncertainty_is_hidden_or_overclaimed**: Uncertainty not disclosed

## Telemetry Schema (SY18)

Metrics tracked for validation effectiveness:

- **repos_validated**: Number of repos validated
- **primitive_compliance_rate**: Percentage of repos with all 4 primitives
- **canonical_mismatches**: Deviations from primitive templates
- **state_versions**: METADATA.md version history
- **user_adaptations**: Operator overrides
- **stop_criteria_triggered**: Validation failures
- **primitives_created**: New primitives generated
- **artifact_deltas**: Compliance report changes
- **target_drift_events**: Repo type changes
- **compression_interventions**: Validation optimizations
- **final_integration_status**: Overall validation status

## Usage

### For Agents
Agents working on HUMMBL repos should:
1. Verify the repo has all 4 primitives before making changes
2. Apply the appropriate validation mode based on repo stake/risk
3. Generate compliance reports after validation
4. Post compliance reports to the coordination bus
5. Maintain state continuity in METADATA.md

### For Operators
Operators should:
1. Review compliance reports before approving changes
2. Approve validation at phase gates
3. Override stop criteria only with explicit justification
4. Monitor telemetry for validation effectiveness
5. Update SHA-pinned dependencies when foundational repos change

## Integration with Base120 Chat Protocol v1

The 4-primitive system applies Base120 Chat Protocol v1 governance components:

- **SY11 governance pattern**: Decision rights distribution ensures proper authority
- **SY17 mode policy**: Three validation modes enable appropriate governance rigor
- **SY18 telemetry schema**: Metrics enable measurement of validation effectiveness
- **State object schema**: METADATA.md maintains validation state
- **Protected invariants**: Rules prevent governance drift
- **Stop/adapt criteria**: Prevent wasted effort and performative rigor

## Attribution

This system builds on:
- **DeepSeek AI**: Base120 Chat Protocol v1 governance pattern
- **Academic foundations**: Semantic versioning, governance theory
- **HUMMBL Research Institute**: 4-primitive system design, validation pipeline
- **Third-party**: Open-source tooling for validation scripts
