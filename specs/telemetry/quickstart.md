# CONN-LGTM-MCP-TELEMETRY — Quickstart

Governing spec: [spec.md](spec.md).

## Scenario: an agent gathers the evidence for a firing alert

Rows: `CONN-LGTM-MCP-TELEMETRY-R002`, `CONN-LGTM-MCP-TELEMETRY-R003`, `CONN-LGTM-MCP-TELEMETRY-R005` and `CONN-LGTM-MCP-TELEMETRY-R012`.

```bash
pytest -v tests/test_alert_evidence.py tests/test_lgtm_metrics_tool.py tests/test_lgtm_logs_tool.py
```

Expected: every test passes (planned: the delivering change adds the tests; the scenario is red until then). The evidence call returns the alert, its rule, the metric window and the log lines, a failed part is named, and a request over a bound is refused before the backend call.
