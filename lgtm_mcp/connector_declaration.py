"""What Grafana LGTM provides to the core (SCION-CONNECTOR-CONTROL-R075.9).

Declared in typed code; the served ``connector://resources`` is derived from it.
"""

from __future__ import annotations

from scion_sdk.manifest.connector_declaration import (
    CapabilityClaim,
    ConnectorDeclaration,
)

DECLARATION = ConnectorDeclaration(
    title="Grafana LGTM",
    capabilities=(
        CapabilityClaim(id="telemetry", tool="lgtm_query_datasource"),
    ),
)
