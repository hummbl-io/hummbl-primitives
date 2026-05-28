# SHA-Pinned Dependencies

## Overview

The 4-primitive system depends on three foundational HUMMBL repos. Dependencies are SHA-pinned to ensure governance continuity and prevent drift.

## Dependency Registry

### hummbl-base120-protocol
- **Purpose**: Base120 Chat Protocol v1 governance components
- **Current version**: 1.0.0
- **SHA**: f19619c89dc9f3f3b7142740454544e6ae91ba1a
- **URL**: https://anvil.tail0ff7b3.ts.net/HUMMBL/hummbl-base120-protocol
- **Provides**:
  - SY11 governance pattern
  - SY17 mode policy
  - SY18 telemetry schema
  - State object schema
  - Protected invariants

### hummbl-basen
- **Purpose**: BaseN transformation schema and validation
- **Current version**: 1.0.0
- **SHA**: 78a20747f69860a208a67384eb2990ff01506abe
- **URL**: https://anvil.tail0ff7b3.ts.net/HUMMBL/hummbl-basen
- **Provides**:
  - BaseN transformation schema
  - Base-N subset (Base6, Base12, Base24, Base36, Base42, BASE120)
  - Transformation registry
  - Validation system
  - Peer review process
  - Test suite

### hummbl-living-ledgers
- **Purpose**: Governance component registry and templates
- **Current version**: 1.0.0
- **SHA**: 0e5c6e0f46468d4ac6483cd5f039735dccc6b3f9
- **URL**: https://anvil.tail0ff7b3.ts.net/HUMMBL/hummbl-living-ledgers
- **Provides**:
  - Governance component schema
  - Attribution templates (DeepSeek AI, academic foundations, HUMMBL, third-party)
  - Living ledger templates (TESTABLE_ASSUMPTIONS, operator-decisions, operator-obligations, hypothesis-candidates, ops-gameboard, BLUEOCEAN)

## Dependency Verification

Before any validation run, the validation engine must:

1. **Verify dependency existence**: Check that each dependency repo exists and is accessible
2. **Verify SHA match**: Check that the SHA of each dependency matches the expected value in this registry
3. **Verify version compatibility**: Check that the version of each dependency is compatible with the current version of the 4-primitive system
4. **Report verification results**: Post verification results to the coordination bus

## Dependency Updates

When a foundational repo is updated:

1. **Update SHA**: Update the SHA in this registry to the new commit
2. **Update version**: Update the version if the dependency's VERSION file changed
3. **Run validation**: Run full validation mode on the 4-primitive system to verify compatibility
4. **Update VERSION**: Bump the VERSION of the 4-primitive system if breaking changes were introduced
5. **Post update notification**: Post an update notification to the coordination bus

## Dependency Drift Prevention

SHA-pinning prevents dependency drift by:

- **Exact version control**: Dependencies are locked to specific commits
- **Reproducible validation**: Validation runs are reproducible across time
- **Governance continuity**: Governance structure cannot drift without explicit operator approval
- **Rollback capability**: Can rollback to previous dependency versions if issues arise

## Dependency Security

Dependencies are hosted on Gitea (tailnet-only) to ensure:

- **Network isolation**: Dependencies are only accessible within the HUMMBL tailnet
- **Access control**: Only authorized users can access dependencies
- **Integrity verification**: SHA verification ensures dependency integrity
- **Supply chain security**: No external dependencies beyond the tailnet

## Dependency Licensing

All foundational dependencies use the HUMMBL Research Institute proprietary license. This ensures:

- **IP protection**: HUMMBL governance IP is protected
- **Consistent licensing**: All dependencies have consistent licensing
- **Commercial use**: Commercial use is permitted under HUMMBL terms
- **Attribution requirements**: Attribution requirements are consistent across dependencies
