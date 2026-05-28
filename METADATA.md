# Primitive Validation State Object

## Run Information
- **run**: [Validation run identifier]
- **mode**: [Validation mode: full/selected/fast]
- **phase_completed**: [Which validation phase completed]
- **target_object**: [Repo being validated]

## Principal
- **principal**: [Operator requesting validation]
- **agent_role**: [Validation engine role]

## Validation Sequence
- **validated_sequence**: [Validation steps completed/remaining]

## Problem Context
- **root_problem**: [Governance issue being addressed]
- **binding_constraint**: [Primary constraint]
- **core_risk**: [Primary governance risk]

## Protected Invariants
- **protected_invariants**:
  - canonical_order: 4 primitives must exist in order
  - exact_codes_and_names: Primitive names must match canon
  - target_object_clarity: Repo type must be clear
  - user_approval_at_phase_gates: Operator must approve validation
  - state_continuity: METADATA.md must maintain continuity
  - distinction_between_HUMMBL_canon_and_assistant_interpretation: Canon vs. interpretation
  - no_generic_model_substitution: No generic primitive templates
  - useful_density: Validation must be useful, not performative
  - artifact_producing_model_application: Validation must produce artifacts

## Standing Constraints
- **standing_constraints**: [Ongoing constraints]

## Stop/Adapt Criteria
- **stop_or_adapt_criteria**:
  - canonical_names_are_wrong: Primitive names don't match canon
  - output_becomes_too_verbose_to_use: Validation output too long
  - model_applications_become_generic: Validation becomes generic
  - target_object_drifts_without_permission: Repo type changes without approval
  - phase_produces_no_operational_value: Validation phase produces no value
  - user_redirects_target: Operator changes validation target
  - transcript_aesthetics_overtake_decision_utility: Form over function
  - uncertainty_is_hidden_or_overclaimed: Uncertainty not disclosed

## Architecture
- **architecture**: [Validation pipeline architecture]

## Interface Contracts
- **interface_contract**: [Primitive interface contracts]

## Model Tiles
- **model_tile**: [Validation model tiles]

## Telemetry
- **telemetry**:
  - repos_validated: [Number of repos validated]
  - primitive_compliance_rate: [Percentage of repos with all 4 primitives]
  - canonical_mismatches: [Deviations from primitive templates]
  - state_versions: [METADATA.md version history]
  - user_adaptations: [Operator overrides]
  - stop_criteria_triggered: [Validation failures]
  - primitives_created: [New primitives generated]
  - artifact_deltas: [Compliance report changes]
  - target_drift_events: [Repo type changes]
  - compression_interventions: [Validation optimizations]
  - final_integration_status: [Overall validation status]

## Next Phase
- **next_phase**: [Next validation phase]
