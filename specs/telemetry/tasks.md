# CONN-LGTM-MCP-TELEMETRY — Implementation tasks

Governing spec: [spec.md](spec.md). Design: [plan.md](plan.md). Rows: [requirements.md](requirements.md).

Each task line reads `- [ ] T001 [P] [US1] <ID>-R012.4 description`. Order is producer first.

- [ ] T001 [US1] CONN-LGTM-MCP-TELEMETRY-R001 Typed clients reach the metrics store, Loki and Tempo.
- [ ] T002 [US1] CONN-LGTM-MCP-TELEMETRY-R002 Metrics are read through one bounded query tool.
- [ ] T003 [US1] CONN-LGTM-MCP-TELEMETRY-R003 Logs are read through one bounded query tool.
- [ ] T004 [US1] CONN-LGTM-MCP-TELEMETRY-R004 Traces are read by id or searched through one tool.
- [ ] T005 [US3] CONN-LGTM-MCP-TELEMETRY-R005 Alert and recording rules are readable.
- [ ] T006 [US3] CONN-LGTM-MCP-TELEMETRY-R006 Rule changes are rendered as change-sets; the connector writes no rule.
- [ ] T007 [US1] CONN-LGTM-MCP-TELEMETRY-R007 Alertmanager configuration and receiver status are readable.
- [ ] T008 [US2] CONN-LGTM-MCP-TELEMETRY-R008 A silence is narrow, short, never hides a protected alert and belongs to a real case.
- [ ] T009 [US1] CONN-LGTM-MCP-TELEMETRY-R009 Alert ingest is idempotent by fingerprint.
- [ ] T010 [US1] CONN-LGTM-MCP-TELEMETRY-R010 Tools are condensed per resource, each with a declared effect class.
- [ ] T011 [US1] CONN-LGTM-MCP-TELEMETRY-R011 Health reports how many tools the connector serves.
- [ ] T012 [US1] CONN-LGTM-MCP-TELEMETRY-R012 The connector gives arbora the alert evidence bundle in one call.
- [ ] T013 [US2] CONN-LGTM-MCP-TELEMETRY-R013 Grafana annotations mark the phases of a heal.
- [ ] T014 [US2] CONN-LGTM-MCP-TELEMETRY-R014 Acknowledge is a bounded case silence; a protected alert is never acknowledged at the alert manager.
- [ ] T015 [US2] CONN-LGTM-MCP-TELEMETRY-R015 Only the verified case that made a silence may expire it.
- [ ] T016 [US1] CONN-LGTM-MCP-TELEMETRY-R016 Alert intake is arbora's receiver; the connector renders the receiver change and reads the heartbeat.
- [ ] T017 [US1] CONN-LGTM-MCP-TELEMETRY-R017 Alert history and firing-since are a named metrics method.
- [ ] T018 [US1] CONN-LGTM-MCP-TELEMETRY-R018 A heal is verified by one named method with one vocabulary.
