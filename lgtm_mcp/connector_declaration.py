"""What Grafana LGTM provides to the core (SCION-CONNECTOR-CONTROL-R075.9).

Declared in typed code; the served ``connector://resources`` is derived from it.
"""

from __future__ import annotations

from scion_sdk.manifest.connector_declaration import (
    CapabilityClaim,
    ConnectorDeclaration,
)
from scion_sdk.manifest.connector_profile import (
    ConnectorProfile,
    ProfileExample,
    ProfilePurpose,
    ProfileSetting,
)

PROFILE = ConnectorProfile(
    sentence=(
        "Look at and manage alerts, silences and dashboards in your Grafana and "
        "Alertmanager, and run queries against Grafana data sources."
    ),
    asks=(
        "Which alerts are firing right now, grouped by label?",
        "Silence the disk-space alerts on host web-01 for two hours with the comment 'planned maintenance'.",
        "List my Grafana dashboards and run this query against the Prometheus data source.",
    ),
    example=ProfileExample(
        tool="lgtm_get_status",
        arguments={},
        text="Returns the status and cluster state of the Alertmanager; nothing is changed.",
    ),
    purposes=(
        ProfilePurpose(
            purpose="Alerts",
            can_do="List alerts and alert groups, and send new alerts to Alertmanager.",
            tools=(
                "lgtm_get_alerts",
                "lgtm_get_alert_groups",
                "lgtm_create_alerts",
                "lgtm_post_alerts",
            ),
        ),
        ProfilePurpose(
            purpose="Silences",
            can_do="List, read, create, update and delete silences that mute alerts.",
            tools=("lgtm_*_silence", "lgtm_*_silences"),
        ),
        ProfilePurpose(
            purpose="Alertmanager status",
            can_do="Read the Alertmanager status and its notification receivers.",
            tools=("lgtm_get_status", "lgtm_get_receivers"),
        ),
        ProfilePurpose(
            purpose="Dashboards",
            can_do="List Grafana dashboards and create a new one.",
            tools=("lgtm_get_dashboards", "lgtm_create_dashboard"),
        ),
        ProfilePurpose(
            purpose="Data source queries",
            can_do="Run a query against a Grafana data source and get the result.",
            tools=("lgtm_query_datasource",),
        ),
        ProfilePurpose(
            purpose="Knowledge graph",
            can_do="Load alerts and dashboards into the knowledge graph as typed nodes.",
            tools=("lgtm_ingest_*",),
        ),
    ),
    settings=(
        ProfileSetting(
            name="ALERTMANAGER_URL",
            required=False,
            meaning="Address of your Alertmanager; needed for alerts and silences.",
            example="https://alertmanager.example.com",
        ),
        ProfileSetting(
            name="GRAFANA_URL",
            required=False,
            meaning="Address of your Grafana; needed for dashboards and queries.",
            example="https://grafana.example.com",
        ),
        ProfileSetting(
            name="LGTM_MCP_BASE_URL",
            required=False,
            meaning="One address used for both services when they share a host.",
        ),
        ProfileSetting(
            name="LGTM_TOKEN",
            required=False,
            meaning="Bearer token for the services.",
        ),
        ProfileSetting(
            name="LGTM_MCP_USERNAME",
            required=False,
            meaning="Username for basic authentication.",
        ),
        ProfileSetting(
            name="LGTM_MCP_PASSWORD",
            required=False,
            meaning="Password for basic authentication.",
        ),
    ),
)

DECLARATION = ConnectorDeclaration(
    title="Grafana LGTM",
    profile=PROFILE,
    capabilities=(
        CapabilityClaim(id="telemetry", tool="lgtm_query_datasource"),
    ),
)
