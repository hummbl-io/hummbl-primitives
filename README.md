# hummbl-primitives

4-primitive system with SHA-pinned dependencies for repo standardization. Applies Base120 Chat Protocol v1 governance pattern to primitive validation, providing canonical governance for HUMMBL repos.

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
- Semantic version (major.minor.patch)
- Version history (CHANGELOG.md recommended)
- Release notes for each version

### 4. AGENTS.md
**Purpose**: Agent guidance and governance
**Required sections**:
- Agent identity and purpose
- Machine identity and role
- Session rules and conventions
- Branching and commit conventions
- Testing conventions
- Safety primitives usage
- Multi-agent coordination (if applicable)

## Governance Pattern Application

### Governance Pattern (SY11)
Decision rights distribution across the 4-primitive system:
- **User (operator)**: Owns approval for repo classification, primitive template selection, validation overrides
- **Canon (4 primitives)**: Owns primitive sequence, primitive templates, invariant rules
- **Assistant (validation engine)**: Owns validation application, compliance reporting, state maintenance
- **State_object (METADATA.md)**: Owns continuity, trace, recovery anchor
- **Phase_gate (CI/CD)**: Owns control transfer, continuation permission

### Mode Policy (SY17)
Three validation modes for appropriate governance rigor based on repo stake/risk:
- **full_validation_mode**: High-stakes repos (critical infrastructure, production systems)
- **selected_validation_mode**: Standard repos (product code, core services)
- **fast_validation_mode**: Low-stakes repos (experimental research, prototypes)

### Telemetry Schema (SY18)
Metrics for tracking primitive validation quality and compounding:
- `repos_validated`: Number of repos validated
- `primitive_compliance_rate`: Percentage of repos with all 4 primitives
- `canonical_mismatches`: Deviations from primitive templates
- `state_versions`: METADATA.md version history
- `user_adaptations`: Operator overrides
- `stop_criteria_triggered`: Validation failures
- `primitives_created`: New primitives generated
- `artifact_deltas`: Compliance report changes
- `target_drift_events`: Repo type changes
- `compression_interventions`: Validation optimizations
- `final_integration_status`: Overall validation status

### State Object Schema
Control surface and memory substrate for primitive validation runs:
- `run`: Primitive validation run identifier
- `mode`: Validation mode (full/selected/fast)
- `phase_completed`: Which validation phase completed
- `target_object`: Repo being validated
- `principal`: Operator requesting validation
- `agent_role`: Validation engine role
- `validated_sequence`: Validation steps completed/remaining
- `root_problem`: Governance issue being addressed
- `binding_constraint`: Primary constraint
- `core_risk`: Primary governance risk
- `protected_invariants`: What cannot change
- `standing_constraints`: Ongoing constraints
- `stop_or_adapt_criteria`: When to stop validation
- `architecture`: Validation pipeline architecture
- `interface_contract`: Primitive interface contracts
- `model_tile`: Validation model tiles
- `telemetry`: Validation metrics
- `next_phase`: Next validation phase

### Protected Invariants
Rules that must not be silently changed:
- `canonical_order`: 4 primitives must exist in order
- `exact_codes_and_names`: Primitive names must match canon
- `target_object_clarity`: Repo type must be clear
- `user_approval_at_phase_gates`: Operator must approve validation
- `state_continuity`: METADATA.md must maintain continuity
- `distinction_between_HUMMBL_canon_and_assistant_interpretation`: Canon vs. interpretation
- `no_generic_model_substitution`: No generic primitive templates
- `useful_density`: Validation must be useful, not performative
- `artifact_producing_model_application`: Validation must produce artifacts

### Stop/Adapt Criteria
When to stop or adapt a primitive validation run:
- `canonical_names_are_wrong`: Primitive names don't match canon
- `output_becomes_too_verbose_to_use`: Validation output too long
- `model_applications_become_generic`: Validation becomes generic
- `target_object_drifts_without_permission`: Repo type changes without approval
- `phase_produces_no_operational_value`: Validation phase produces no value
- `user_redirects_target`: Operator changes validation target
- `transcript_aesthetics_overtake_decision_utility`: Form over function
- `uncertainty_is_hidden_or_overclaimed`: Uncertainty not disclosed

## Dependencies

### SHA-Pinned Dependencies
This repo SHA-pins the following governance components:
- `hummbl-base120-protocol` v1.0.0 (SHA: f19619c)
- `hummbl-basen` v1.0.0 (SHA: 78a2074)
- `hummbl-living-ledgers` v1.0.0 (SHA: 0e5c6e0)

See DEPENDENCIES.md for the dependency registry and verification procedures.

### Dependency Verification
Before validation, verify:
- All SHA-pinned dependencies exist in governance component registry
- SHAs match expected versions
- No circular dependencies
- All dependencies are validated

## Validation Pipeline

### Phase 1: Primitive Existence Check
- Verify all 4 primitives exist in repo
- Check primitive names match canon
- Verify primitive order is correct

### Phase 2: Template Compliance Check
- Verify README.md has required sections
- Verify LICENSE is valid and consistent
- Verify VERSION follows SemVer
- Verify AGENTS.md has required sections

### Phase 3: Dependency Verification
- Verify SHA-pinned dependencies exist
- Verify SHAs match governance component registry
- Verify no circular dependencies

### Phase 4: Compliance Report Generation
- Generate compliance report with pass/fail status
- Report canonical mismatches
- Report validation failures
- Report user adaptations

## Relationship to Other Repos

- **Dependencies**: SHA-pins `hummbl-base120-protocol`, `hummbl-basen`, `hummbl-living-ledgers`
- **Dependents**: None (foundational system)
- **Related**: `hummbl-utf` (uses 4-primitive system for repo classification)
- **Fleet Governance**: See `FLEET_GOVERNANCE.md` for how internal fleet governance patterns align with public HUMMBL primitives

## Governance

- Maintained under HUMMBL governance; canonical repo is on GitHub (hummbl-io org)
- Changes should use branches, pull requests, and bus receipts for consequential updates
- Do not add secrets, credentials, private keys, or unreviewed vendor code

## Next Actions

1. Define the repo owner and maintenance agent
2. Add primitive validation pipeline implementation
3. Add compliance report generation
4. Add METADATA.md state object implementation
5. Add CI/CD integration for primitive validation
6. Add governance component registry integration
7. Re-run portfolio scoring after first substantive implementation pass

## Validation

4-primitive system is new as of May 2026. Validation pending:
- Primitive validation pipeline validation
- Compliance report generation validation
- METADATA.md state object validation
- CI/CD integration validation
- Governance component registry integration validation

## License

Dual-licensed under MIT OR Apache-2.0 — see [LICENSE](LICENSE), [LICENSE-MIT](LICENSE-MIT), and [LICENSE-APACHE](LICENSE-APACHE).

## Attribution

4-primitive system designed as first application of BaseN + Base120 blue ocean strategy in May 2026.
