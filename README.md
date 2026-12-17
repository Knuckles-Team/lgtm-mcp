# Grafana LGTM

[Pages](https://knuckles-team.github.io/lgtm-mcp/) | [Canopy](https://knuckles-team.github.io/architecture/#repo=lgtm-mcp) | [Organization](https://knuckles-team.github.io/)

[![PyPI](https://img.shields.io/pypi/v/lgtm-mcp)](https://pypi.org/project/lgtm-mcp/) [![License](https://img.shields.io/pypi/l/lgtm-mcp)](LICENSE) [![CI](https://github.com/Knuckles-Team/lgtm-mcp/actions/workflows/connector.yml/badge.svg)](https://github.com/Knuckles-Team/lgtm-mcp/actions/workflows/connector.yml)

Look at and manage alerts, silences and dashboards in your Grafana and Alertmanager, and run queries against Grafana data sources.

## What you can ask

- Which alerts are firing right now, grouped by label?
- Silence the disk-space alerts on host web-01 for two hours with the comment 'planned maintenance'.
- List my Grafana dashboards and run this query against the Prometheus data source.

## Use it through Arbora

```bash
arbora plugin install --harness <harness>
```

`<harness>` is one of `claude-code`, `opencode`, `codex`, `grok`. Then ask your harness to find the tools: `find(intent="Grafana LGTM tools")`. Arbora serves this connector as the fleet server `lgtm-mcp`.

If `find` does not list the tools, the connector is not enabled in your Arbora yet. Ask the operator of your Arbora to enable `lgtm-mcp`, or start it yourself as below.

Without Arbora, install the package and start the server yourself:

```bash
pip install lgtm-mcp
lgtm-mcp --transport stdio
```

## Example

Returns the status and cluster state of the Alertmanager; nothing is changed.

```python
act(
    op="fleet.call",
    params={
        "server": "lgtm-mcp",
        "tool": "lgtm_get_status",
        "arguments": {},
    },
)
```

## Tools by purpose

16 tools; 7 only read and change nothing. The last column names every tool that changes or removes data.

| Purpose | What you can do | Tools that change or remove data |
|---|---|---|
| Alerts | List alerts and alert groups, and send new alerts to Alertmanager. | `lgtm_create_alerts`, `lgtm_post_alerts` |
| Silences | List, read, create, update and delete silences that mute alerts. | `lgtm_create_silence`, `lgtm_delete_silence`, `lgtm_post_silences` |
| Alertmanager status | Read the Alertmanager status and its notification receivers. | none |
| Dashboards | List Grafana dashboards and create a new one. | `lgtm_create_dashboard` |
| Data source queries | Run a query against a Grafana data source and get the result. | `lgtm_query_datasource` |
| Knowledge graph | Load alerts and dashboards into the knowledge graph as typed nodes. | `lgtm_ingest_alerts`, `lgtm_ingest_dashboards` |

## Settings

| Setting | Required | What it does |
|---|---|---|
| `ALERTMANAGER_URL` | no | Address of your Alertmanager; needed for alerts and silences. |
| `GRAFANA_URL` | no | Address of your Grafana; needed for dashboards and queries. |
| `LGTM_MCP_BASE_URL` | no | One address used for both services when they share a host. |
| `LGTM_TOKEN` | no | Bearer token for the services. |
| `LGTM_MCP_USERNAME` | no | Username for basic authentication. |
| `LGTM_MCP_PASSWORD` | no | Password for basic authentication. |

Transport, port, TLS profile and telemetry settings that every connector shares come from the SDK (`SCION_*` and `MCP_*`; see the scion-sdk documentation). Secrets are never written to logs.

## Development

```bash
scripts/bootstrap.sh
uv run pytest
```

Architecture and the full environment-variable reference are in [`docs/`](docs/).

## License

MIT. See [LICENSE](LICENSE).
