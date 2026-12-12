# CONN-LGTM-MCP-CONNECTOR-CONTENT — Quickstart

Governing spec: [spec.md](spec.md).

## Scenario: the served surface accounts for the whole LGTM stack universe

Rows: `CONN-LGTM-MCP-CONNECTOR-CONTENT-R003` to
`CONN-LGTM-MCP-CONNECTOR-CONTENT-R003.36`.

```bash
pytest -v tests/test_surface_contracts.py
```

Expected: every test passes (planned: the regenerating change adds
`tests/test_surface_contracts.py`; the scenario is red until then). The
client's `(verb, path)` set covers the pinned Grafana + Alertmanager
universe, every operation is served by exactly one typed tool with its
contract, link and location, and a second generation pass is
byte-identical to the committed surface.
