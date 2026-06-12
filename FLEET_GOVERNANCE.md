# Fleet Governance Patterns

How internal fleet governance aligns with public HUMMBL primitives.

## Overview

This document bridges the gap between **internal fleet governance** (agent authority, bus protocol, cross-agent consistency) and **public HUMMBL primitives** (Governance Bus, Delegation Tokens, Kill Switch, etc.). The internal governance patterns we use in production validate and inform the primitive library design.

## Two-Layer Governance Architecture

### Layer 1: Internal Fleet Governance (Operational)
- **Scope**: Agent authority, role definition, bus protocol, cross-agent coordination
- **Location**: `.agents/rules/`, `.devin/AGENTS.md`, bus protocol files
- **Purpose**: Define how agents interact, who has authority, what message types are allowed
- **Example**: Devin as non-principal execution lane, fleet position language across 17+ guardrails

### Layer 2: Public Primitives (Product)
- **Scope**: Governance libraries sold as Python packages
- **Location**: hummbl-governance PyPI package, hummbl.io/primitives/
- **Purpose**: Provide reusable governance machinery for external adoption
- **Example**: `hummbl-governance` library with 25 primitives, 1031 tests

## Mapping Internal Patterns to Public Primitives

### 1. Agent Authority ↔ Delegation Tokens

**Internal Pattern** (from our review):
```
Fleet position:
- Operator and Codex are the principal engineering/governance authorities.
- Devin is an operator-assigned execution/runtime support lane (SWE-1.6), not a principal authority.
```

**Public Primitive**: `hummbl_governance.delegation`
- **Connection**: Internal authority structure determines how delegation tokens are scoped and validated
- **Implementation**: The `DelegationToken` class (HMAC-SHA256 signed capability tokens) enforces the authority boundaries defined in internal governance
- **Use Case**: When Devin needs to delegate a task to another agent, the DCT scope reflects Devin's non-principal status

### 2. Bus Protocol ↔ Governance Bus Primitive

**Internal Pattern** (from our review):
```
Valid types: PROPOSAL, ACK, STATUS, SITREP, BLOCKED, DECISION, QUESTION, MILESTONE, HANDOFF, REVIEW, RECEIPT, WIP_START, WIP_END, COMPLETE, TASK_COMPLETE, HEARTBEAT, VERIFY, APPROVE, REJECT, ALERT, VETO, HRSI_CHECKIN

For review-gate types (PROPOSAL, ACK, REVIEW, BLOCKED, VETO, APPROVE, REJECT), include the mandatory review fields from bus-lexicon.md: artifact, artifact_state, proof_source, proof, next_owner.
```

**Public Primitive**: `hummbl_governance.coordination_bus`
- **Connection**: Internal bus protocol defines the operational rules that the primitive implements
- **Implementation**: The `GovernanceBus` class provides append-only JSONL audit log with the same message types and proof field requirements
- **Use Case**: Internal fleet bus messages can be directly consumed by the GovernanceBus primitive for compliance reporting

### 3. Evidence Requirements ↔ Compliance Mapper

**Internal Pattern** (from our review):
```
For review-gate types (PROPOSAL, ACK, REVIEW, BLOCKED, VETO, APPROVE, REJECT), include the mandatory review fields from bus-lexicon.md: artifact, artifact_state, proof_source, proof, next_owner.
```

**Public Primitive**: `hummbl_governance.compliance_mapper`
- **Connection**: Internal evidence requirements generate the audit trails that compliance mapper processes
- **Implementation**: The `ComplianceMapper` class parses governance bus JSONL files and extracts cryptographic evidence to satisfy SOC2, GDPR, and OWASP controls
- **Use Case**: Internal governance traces with proper proof fields automatically generate SOC2/ GDPR compliance reports

### 4. Safety Boundaries ↔ Kill Switch

**Internal Pattern** (from operating-model.md):
```
Hard safety rules outrank ordinary instructions: no secrets exposure, no hook bypass, no unauthorized destructive operations, no protected-surface writes, and no fabricated claims.
```

**Public Primitive**: `hummbl_governance.kill_switch`
- **Connection**: Internal safety boundaries inform kill switch trigger conditions
- **Implementation**: The `KillSwitch` class provides four-mode emergency halt (DISENGAGED, HALT_NONCRITICAL, HALT_ALL, EMERGENCY) that can be triggered when internal safety boundaries are violated
- **Use Case**: When an agent attempts a protected-surface write, the kill switch can be engaged to halt the operation

### 5. Fleet Position Language ↔ Base120 Models

**Internal Pattern** (from our review):
```
Fleet position:
- Operator and Codex are the principal engineering/governance authorities.
- Devin is an operator-assigned execution/runtime support lane (SWE-1.6), not a principal authority.
```

**Public Primitive**: `hummbl_governance.base120` (via basen MCP server)
- **Connection**: Internal fleet position language reflects Base120 mental models for authority and decision rights
- **Implementation**: Base120 models (e.g., P1 First Principles) provide structured reasoning for agent authority and governance decisions
- **Use Case**: When determining whether an agent can take a consequential action, Base120 models provide the reasoning framework

## Production Validation

The internal fleet governance patterns we reviewed are **operationally battle-tested**:

- **17+ guardrails files** updated with consistent fleet position language
- **Cross-agent consistency** verified across Codex, Devin, OpenCode, Claude Code, Gemini, Kai, Apex, Nexus, and 10+ specialist agents
- **Bus protocol alignment** ensured between internal rules and canonical bus-protocol.md
- **Evidence requirements** standardized for review-gate message types

These patterns are the **real-world operational foundation** that validates the primitive library design.

## Case Study: Devin Governance Alignment

The Devin governance review we just completed demonstrates the connection:

**Internal Change**: Updated `.devin/AGENTS.md` to:
- Remove stale COMMAND message type
- Add mandatory proof field requirements for review-gate types
- Align data-tier terminology to T2-ZEN-30d

**Public Primitive Impact**:
- **Governance Bus**: Devin's updated message types and proof fields align with `coordination_bus` primitive requirements
- **Compliance Mapper**: Devin's proof field requirements generate better SOC2/GDPR evidence
- **Delegation Tokens**: Devin's non-principal authority status informs DCT scope when delegating tasks

## Future Work

### Immediate
- Document this relationship on hummbl.io (new "Fleet Governance" section)
- Add case studies showing how internal patterns validate primitive design
- Create pattern documentation for agent authority structures

### Medium-term
- Productize agent authority framework as a governance pattern
- Create internal-to-public mapping documentation
- Develop governance maturity assessment based on pattern adoption

### Long-term
- Auto-generate compliance reports from internal governance traces
- Build governance pattern library as public primitives
- Create fleet governance certification program

## References

- **Internal Governance**: `.agents/rules/`, `.devin/AGENTS.md`, `bus-protocol.md`, `bus-lexicon.md`
- **Public Primitives**: `hummbl-governance` PyPI package, hummbl.io/primitives/
- **Compliance Framework**: `hummbl_governance.compliance_mapper` (SOC2, GDPR, OWASP)
- **Base120**: `hummbl_governance.base120` (120 canonical mental models)

## Version History

- **2026-06-12**: Initial documentation of fleet governance patterns and public primitive alignment
