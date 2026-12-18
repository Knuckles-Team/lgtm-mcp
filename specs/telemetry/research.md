# CONN-LGTM-MCP-TELEMETRY — Research

## Grounding

- Caller: `lgtm_mcp/mcp_server.py:27` registers `lgtm_ingest_alerts`; `lgtm_mcp/mcp_server.py:59` registers `lgtm_ingest_dashboards`.
- Entry point: `lgtm_mcp/connector_contracts.py:250` declares `lgtm_query_datasource` with `datasource_id` and `query` only.
- Data store: none; the connector stores nothing (`lgtm_mcp/kg_ingest.py:1` pushes to the engine only).
- Client: `lgtm_mcp/api/api_client_alertmanager.py:7` to `:100` (status, receivers, silences, alerts, groups); `lgtm_mcp/api/api_client_grafana.py:5` to `:13` (dashboards, query_datasource).
- Contract: `contracts/arbora-triage-reads.md:1` and `contracts/approval-proof.md:1`.
- Existing row: `CONN-LGTM-MCP-CONNECTOR-CONTENT-R003` (generated surface census, Grafana and Alertmanager only).
- Cross-repo row: `SCION-CONNECTOR-CONTROL-R944` (approval proof port).
- Observed gap: an earlier consumer called tool names that the door no longer serves, so the surface and its callers must move together (`lgtm_mcp/mcp_server.py:22`).

## Assumptions

- A-1: The metrics store, Loki and Tempo are reachable from the connector pod. Status: resolved-by-fact `lgtm_mcp/auth.py:1`, which builds the clients from URL settings. Decision: configure three base URLs.
- A-2: A rule change for the metrics store cannot use an API. Status: resolved-by-fact `lgtm_mcp/api/api_client_alertmanager.py:7`, which exposes status reads and no rule or receiver write. Decision: refuse with `RULES_ARE_FILE_CONFIG`.
- A-3: A silence longer than 1 h in total is a sign of a missing fix. Status: decided D-1. Decision: cap at 1 h per alert fingerprint over 24 h; a longer mute is a rule change and needs an approval proof.
- A-4: Loki rules are file configuration like the metrics store rules. Status: decided D-2. Decision: the connector writes no rule and renders a change-set, so the deployed set always equals the rules repository.

## Gap sweep

- crud: CONN-LGTM-MCP-TELEMETRY-R006
- consumers: CONN-LGTM-MCP-TELEMETRY-R012
- config: CONN-LGTM-MCP-TELEMETRY-R001
- docs: n/a: the packaged skills are the documentation and the content spec owns them
- observability: CONN-LGTM-MCP-TELEMETRY-R011
- security-privacy: CONN-LGTM-MCP-TELEMETRY-R007
- performance: CONN-LGTM-MCP-TELEMETRY-R002
- deploy: n/a: the connector image carries the rows with no new service
- non-goals: CONN-LGTM-MCP-TELEMETRY-R006

## Contradictions

- same-repo: none found against `CONN-LGTM-MCP-CONNECTOR-CONTENT`, which owns the generated surface and does not state bounds
- cross-repo-index: none found with `pipelines-hook spec-id-index`
- constitution: none found
- ecosystem-boundaries: none found; the connector owns calls and tools, arbora owns the triage loop

## Alternatives

- Keep `lgtm_query_datasource` as the only query path. Rejected: it has no bounds and no typed result, so an agent can read an unbounded range; the tool is retired (hard cutover).
- Write Loki rules through the ruler API with an approval proof. Rejected: the deployed set would differ from the rules repository, which the drift check treats as a finding.
- One tool per backend operation. Rejected: the connector tool rule is one condensed tool per resource with a `method` parameter.
- Write metrics store rules through an API. Rejected: the rules are file configuration and a change needs review in the rules repository.

## Review

- Author: the lgtm-mcp spec lane
- Reviewer: independent spec red-team, 2026-12-18
- R-1: L-B1 the verify seam did not match its consumers. Closed by: CONN-LGTM-MCP-TELEMETRY-R018
- R-2: L-B2 the silence guard could be bypassed and could hide the monitor. Closed by: CONN-LGTM-MCP-TELEMETRY-R008
- R-3: L-B3 redaction was a dangling clause and an unbounded read stayed. Closed by: CONN-LGTM-MCP-TELEMETRY-R010
