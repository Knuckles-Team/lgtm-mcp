# CONN-LGTM-MCP-TELEMETRY — Metric, log and trace reads, rule management and alert subscription

Part: conn.infra.lgtm-mcp — lgtm-mcp

Owner: lgtm-mcp. Cross-repo IDs: `SCION-CONNECTOR-CONTROL-R944`, `SCION-CONNECTOR-CONTROL-R025.7.1`. Consumer seam: the arbora native-monitoring spec (see [contracts/arbora-triage-reads.md](contracts/arbora-triage-reads.md)).

## Purpose and user stories

The `lgtm-mcp` server lets an agent investigate an alert: read the metrics, logs and traces around it, read the rules and the receiver status, silence one case's alert safely, and obtain a rule change as a change-set for review.

## Why a new spec

The specs of this repository were read. `CONN-LGTM-MCP-CONNECTOR-CONTENT` owns packaged content and the generated surface census; none owns typed telemetry reads, rule management or the silence guard. This spec states them for this connector only.

## Scope and interfaces

In scope: the rows of [requirements.md](requirements.md). Out of scope: the SDK approval port and the engine, which own the shared capabilities; the alert rules themselves, which live in the rules repository; the triage state machine, which arbora and medulla own.

## User Scenarios & Testing

### User Story 1 - An agent gathers evidence for a firing alert (Priority: P1)

The triage agent reads the alert, the rule that fired, the metric window and the log lines in bounded, typed answers.

**Acceptance Scenarios**:

1. **Given** an alert fires, **When** the agent calls `lgtm_alertmanager` with `evidence`, **Then** it receives the alert, rule, metrics and logs, with any failed part named. Planned test: `tests/test_alert_evidence.py::test_a_failed_part_is_named_and_the_rest_returned`.

### User Story 2 - A silence is safe by construction (Priority: P1)

A silence belongs to a verified open case, hides exactly one non-protected alert and lasts at most 1 h in total per alert.

**Acceptance Scenarios**:

1. **Given** a silence with no case id, **When** it is created, **Then** it is refused with `SILENCE_CASE_REQUIRED`. Planned test: `tests/test_silence_guard.py::test_broad_protected_unverified_or_over_bound_silences_are_refused`.

### User Story 3 - Rule changes follow the rule's real home (Priority: P2)

Every rule, metrics store or Loki, is file configuration; the connector renders the change-set and writes no rule.

**Acceptance Scenarios**:

1. **Given** a write to a rule, **When** it is requested, **Then** it is refused with `RULES_ARE_FILE_CONFIG`. Planned test: `tests/test_lgtm_rules_write.py::test_no_write_method_exists_and_a_proposal_renders_the_rule_file`.

### Edge Cases

- If a query exceeds a bound, the call is refused before the backend sees it (`CONN-LGTM-MCP-TELEMETRY-R002`, `CONN-LGTM-MCP-TELEMETRY-R003`, `CONN-LGTM-MCP-TELEMETRY-R004`).
- If the connector is up with no served tools, health says `not_served` (`CONN-LGTM-MCP-TELEMETRY-R011`).
- If an alert is replayed, no second node is written (`CONN-LGTM-MCP-TELEMETRY-R009`).

## Requirements

- **FR-001**: Backend clients. Rows: `CONN-LGTM-MCP-TELEMETRY-R001`.
- **FR-002**: Bounded reads of metrics, logs and traces. Rows: `CONN-LGTM-MCP-TELEMETRY-R002`, `CONN-LGTM-MCP-TELEMETRY-R003`, `CONN-LGTM-MCP-TELEMETRY-R004`.
- **FR-003**: Rule and receiver reads. Rows: `CONN-LGTM-MCP-TELEMETRY-R005`, `CONN-LGTM-MCP-TELEMETRY-R007`.
- **FR-004**: Rule change-sets and the silence guard. Rows: `CONN-LGTM-MCP-TELEMETRY-R006`, `CONN-LGTM-MCP-TELEMETRY-R008`.
- **FR-005**: Idempotent ingest, condensed surface, health and evidence. Rows: `CONN-LGTM-MCP-TELEMETRY-R009`, `CONN-LGTM-MCP-TELEMETRY-R010`, `CONN-LGTM-MCP-TELEMETRY-R011`, `CONN-LGTM-MCP-TELEMETRY-R012`.
- **FR-006**: Case marks, acknowledge, owned rollback, intake support, alert history and heal verification. Rows: `CONN-LGTM-MCP-TELEMETRY-R013`, `CONN-LGTM-MCP-TELEMETRY-R014`, `CONN-LGTM-MCP-TELEMETRY-R015`, `CONN-LGTM-MCP-TELEMETRY-R016`, `CONN-LGTM-MCP-TELEMETRY-R017`, `CONN-LGTM-MCP-TELEMETRY-R018`.

## Success Criteria

- **SC-001**: A range query over 24 h, a log limit over 5000 lines and a silence past the 1 h bound are each refused before any backend call. Rows: `CONN-LGTM-MCP-TELEMETRY-R002`, `CONN-LGTM-MCP-TELEMETRY-R003`, `CONN-LGTM-MCP-TELEMETRY-R008`.
- **SC-002**: A replayed alert batch writes zero new nodes. Rows: `CONN-LGTM-MCP-TELEMETRY-R009`.
- **SC-003**: A connector that serves no tools reports `not_served`. Rows: `CONN-LGTM-MCP-TELEMETRY-R011`.
- **SC-004**: A silence of another case is never expired and a no-data or silenced verify never passes. Rows: `CONN-LGTM-MCP-TELEMETRY-R015`, `CONN-LGTM-MCP-TELEMETRY-R018`.

## Cross-connector use cases

The alert evidence of this connector joins with the classes other fleet connectors serve through the shared repository key node of the secret-repo-reference link contract. Each competency question joins this connector's classes with the classes served by at least two other fleet connectors.

### CQ-1 Which firing alerts concern a repository whose merge requests gitlab-api serves and whose credentials openbao-mcp holds?

- Join keys: the repository key `repository:{host}/{owner}/{name}` minted by the contract's normalizer from each connector's own repository field
- OWL: Alert securesRepository core:securesRepository, a sub-property over the shared key node; gitlab-api Repository carries the key as anchor, openbao-mcp SecretMount as reference
- SHACL: every Alert edge targets exactly one key node whose key matches the repository pattern; no key carries a credential
- UQL: SELECT ?a ?r WHERE { ?a a core:Alert ; core:securesRepository ?r . ?r core:hasLinkKey ?k }

### CQ-2 Which repositories have a firing alert here, a stored credential item in vaultwarden-mcp and a failed pipeline in gitlab-api?

- Join keys: the repository key shared by Alert, VaultwardenCardItem and the gitlab-api repository records
- OWL: Alert securesRepository and VaultwardenCardItem securesRepository reach the same key node; gitlab-api Pipeline is an anchor of that key
- SHACL: an Alert holds at most one securesRepository edge per distinct repository URL it records
- UQL: SELECT ?r ?a ?i WHERE { ?a core:securesRepository ?r . ?i core:securesRepository ?r }

### CQ-3 Which alert severities cluster on repositories whose secrets are held in both openbao-mcp and vaultwarden-mcp?

- Join keys: the repository key, joined to the alert severity label
- OWL: Alert severity over the securesRepository key; SecretMount and VaultwardenCardItem reference the same key
- SHACL: severity is one string drawn from the alert labels; the key node carries the contract and the key only
- UQL: SELECT ?r ?s WHERE { ?a core:securesRepository ?r ; core:severity ?s }

## Assumptions

- The metrics store, Loki and Tempo expose their standard HTTP APIs inside the cluster.
- The SDK approval port and redaction helper are at the floors declared in `pyproject.toml`.

## Traceability

| Label | Rows | Design section | Test ID | Evidence |
|---|---|---|---|---|
| FR-001 | `CONN-LGTM-MCP-TELEMETRY-R001` | [plan.md](plan.md) | T-001 | [test-spec.md](test-spec.md) |
| FR-002 | `CONN-LGTM-MCP-TELEMETRY-R002`, `CONN-LGTM-MCP-TELEMETRY-R003`, `CONN-LGTM-MCP-TELEMETRY-R004` | [plan.md](plan.md) | T-002, T-003, T-004 | [test-spec.md](test-spec.md) |
| FR-003 | `CONN-LGTM-MCP-TELEMETRY-R005`, `CONN-LGTM-MCP-TELEMETRY-R007` | [plan.md](plan.md) | T-005, T-007 | [test-spec.md](test-spec.md) |
| FR-004 | `CONN-LGTM-MCP-TELEMETRY-R006`, `CONN-LGTM-MCP-TELEMETRY-R008` | [plan.md](plan.md) | T-006, T-008 | [test-spec.md](test-spec.md) |
| FR-005 | `CONN-LGTM-MCP-TELEMETRY-R009`, `CONN-LGTM-MCP-TELEMETRY-R010`, `CONN-LGTM-MCP-TELEMETRY-R011`, `CONN-LGTM-MCP-TELEMETRY-R012` | [plan.md](plan.md) | T-009, T-010, T-011, T-012 | [test-spec.md](test-spec.md) |
| FR-006 | `CONN-LGTM-MCP-TELEMETRY-R013`, `CONN-LGTM-MCP-TELEMETRY-R014`, `CONN-LGTM-MCP-TELEMETRY-R015`, `CONN-LGTM-MCP-TELEMETRY-R016`, `CONN-LGTM-MCP-TELEMETRY-R017`, `CONN-LGTM-MCP-TELEMETRY-R018` | [plan.md](plan.md) | T-013, T-014, T-015, T-016, T-017, T-018 | [test-spec.md](test-spec.md) |
