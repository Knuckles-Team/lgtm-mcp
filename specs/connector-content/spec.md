# CONN-LGTM-MCP-CONNECTOR-CONTENT — The connector serves its packaged content

Part: conn.infra.lgtm-mcp — lgtm-mcp

Owner: lgtm-mcp. Cross-repo IDs: `SCION-CONNECTOR-CONTROL-R071`, `SCION-CONNECTOR-CONTROL-R073`.

## Purpose and user stories

The `lgtm-mcp` server serves its packaged skills, prompts and ontology to any client, with no wiring of its own.

## Why a new spec

The specs of this repository were read; none owns this capability. This spec states it for this connector only.

## Scope and interfaces

In scope: the rows of [requirements.md](requirements.md). Out of scope: the SDK modules and the engine, which own the shared capabilities.

## User Scenarios & Testing

### User Story 1 - The connector serves its packaged content (Priority: P1)

The `lgtm-mcp` server serves its packaged skills, prompts and ontology to any client, with no wiring of its own.

**Acceptance Scenarios**:

1. **Given** the connector is configured, **When** the behaviour of row `CONN-LGTM-MCP-CONNECTOR-CONTENT-R001` (default content) is exercised, **Then** `resources/list` includes `skill://` and `ontology://`; `prompts/list` includes each packaged prompt. Planned test: `tests/test_default_content_surfaces.py::test_default_content_lists_skill_and_ontology_resources_and_prompts`.

### Edge Cases

- If `CONN-LGTM-MCP-CONNECTOR-CONTENT-R001` is not met, its proving test fails: default content.

## Requirements

- **FR-001**: Default content. Rows: `CONN-LGTM-MCP-CONNECTOR-CONTENT-R001`.
- **FR-002**: Dashboard author agent: keep dashboards accurate and answerable from their data sources. Rows: `CONN-LGTM-MCP-CONNECTOR-CONTENT-R006`.
- **FR-003**: On-call responder agent: triage firing alerts and silence noise safely while the cause is fixed. Rows: `CONN-LGTM-MCP-CONNECTOR-CONTENT-R007`.
- **FR-004**: LGTM operator agent. Rows: `CONN-LGTM-MCP-CONNECTOR-CONTENT-R008`.

## Success Criteria

- **SC-001**: `resources/list` includes `skill://` and `ontology://`; `prompts/list` includes each packaged prompt. Planned test: `tests/test_default_content_surfaces.py::test_default_content_lists_skill_and_ontology_resources_and_prompts`. Rows: `CONN-LGTM-MCP-CONNECTOR-CONTENT-R001`.
- **SC-002**: The prompt `lgtm-mcp-dashboard-author` is named by exactly one row that states its outcome, tools, changes, approvals and refusals. Rows: `CONN-LGTM-MCP-CONNECTOR-CONTENT-R006`.
- **SC-003**: The prompt `lgtm-mcp-on-call-responder` is named by exactly one row that states its outcome, tools, changes, approvals and refusals. Rows: `CONN-LGTM-MCP-CONNECTOR-CONTENT-R007`.
- **SC-004**: The prompt `lgtm-mcp-operator` is named by exactly one row that states its outcome, tools, changes, approvals and refusals. Rows: `CONN-LGTM-MCP-CONNECTOR-CONTENT-R008`.

## Cross-connector use cases

The LGTM alert records join with the classes other fleet connectors serve through the shared repository key node of the secret-repo-reference link contract. Each competency question joins this connector's classes with the classes served by at least two other fleet connectors.

### CQ-1 Which firing alerts concern a repository whose pull requests github-agent serves and whose credentials openbao-mcp holds?

- Join keys: the repository key `repository:{host}/{owner}/{name}` minted by the contract's normalizer from each connector's own repository field
- OWL: Alert securesRepository core:securesRepository, a sub-property over the shared key node; github-agent Repository carries the key as anchor, openbao-mcp SecretMount as reference
- SHACL: every Alert edge targets exactly one key node whose key matches the repository pattern; no key carries a credential
- UQL: SELECT ?a ?r WHERE { ?a a core:Alert ; core:securesRepository ?r . ?r core:hasLinkKey ?k }

### CQ-2 Which repositories have both a firing alert here and a stored credential item in vaultwarden-mcp, and which github-agent check runs ran against them?

- Join keys: the repository key shared by Alert, VaultwardenCardItem and the github-agent repository records
- OWL: Alert securesRepository and VaultwardenCardItem securesRepository reach the same key node; github-agent CheckRun is an anchor of that key
- SHACL: an Alert holds at most one securesRepository edge per distinct repository URL it records
- UQL: SELECT ?r ?a ?i WHERE { ?a core:securesRepository ?r . ?i core:securesRepository ?r }

### CQ-3 Which alert severities cluster on repositories whose secrets are held in both openbao-mcp and vaultwarden-mcp?

- Join keys: the repository key, joined to the alert severity label
- OWL: Alert severity over the securesRepository key; SecretMount and VaultwardenCardItem reference the same key
- SHACL: severity is one string drawn from the alert labels; the key node carries the contract and the key only
- UQL: SELECT ?r ?s WHERE { ?a core:securesRepository ?r ; core:severity ?s }

## Assumptions

- The external system is reachable with operator-supplied credentials.
- The SDK and engine contracts the rows cite are at the floors declared in `pyproject.toml`.

## Traceability

| Label | Rows | Design section | Test ID | Evidence |
|---|---|---|---|---|
| FR-001 | `CONN-LGTM-MCP-CONNECTOR-CONTENT-R001` | [plan.md](plan.md) | T-001 | [test-spec.md](test-spec.md) |
| FR-002 | `CONN-LGTM-MCP-CONNECTOR-CONTENT-R006` | [plan.md](plan.md) | T-002 | [test-spec.md](test-spec.md) |
| FR-003 | `CONN-LGTM-MCP-CONNECTOR-CONTENT-R007` | [plan.md](plan.md) | T-003 | [test-spec.md](test-spec.md) |
| FR-004 | `CONN-LGTM-MCP-CONNECTOR-CONTENT-R008` | [plan.md](plan.md) | T-004 | [test-spec.md](test-spec.md) |
