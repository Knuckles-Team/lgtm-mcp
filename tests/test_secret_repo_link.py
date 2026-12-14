"""CONN-LGTM-MCP-CONNECTOR-CONTENT-R004: an alert names the repository it concerns through the shared key node."""

from __future__ import annotations

import secrets

import pytest
from link_harness import run_source, served_sources
from scion_sdk.ingest.live_declaration import load_declaration
from scion_sdk.links import get_contract, key_node_id, normalize_key

pytestmark = pytest.mark.spec("CONN-LGTM-MCP-CONNECTOR-CONTENT-R004")

CONTRACT = "secret-repo-reference"
SECRET = secrets.token_hex(16)


def _alert_source():
    declaration = load_declaration("lgtm_mcp")
    return next(s for s in declaration.sources if s.source_id == "lgtm-alerts")


def _alert(fingerprint: str, repository_url: object, **annotations: str) -> dict:
    return {
        "fingerprint": fingerprint,
        "labels": {"alertname": "LeakedCredential", "severity": "critical"},
        "annotations": {"repository_url": repository_url, **annotations},
        "status": {"state": "active"},
        "generatorURL": "https://grafana.example.test/alerting/1",
    }


def test_the_alert_source_declares_a_reference_edge() -> None:
    edges = _alert_source().edges
    assert len(edges) == 1
    assert (edges[0].contract, edges[0].role) == (CONTRACT, "reference")
    assert edges[0].relationship == get_contract(CONTRACT).reference_relationship


def test_alert_edge_mints_the_shared_key_through_the_contract() -> None:
    run = run_source(
        _alert_source(),
        [
            _alert("a1", "https://GitHub.com/Acme/Widgets.git"),
            _alert("a2", "git@github.com:acme/widgets"),
        ],
    )
    key = normalize_key(get_contract(CONTRACT), "https://github.com/acme/widgets")
    assert key == "repository:github.com/acme/widgets"
    edges = run.edges("securesRepository")
    assert len(edges) == 2
    assert {str(e.target) for e in edges} == {key_node_id(get_contract(CONTRACT), key)}
    assert run.report.link_refusals == 0


def test_an_unusable_repository_is_refused_for_that_edge_only() -> None:
    run = run_source(
        _alert_source(),
        [
            _alert("good", "https://github.com/acme/widgets"),
            _alert("bad", "not a repository url"),
        ],
    )
    assert run.report.state == "completed"
    assert len(run.edges("securesRepository")) == 1
    assert run.report.link_refusals == 1
    sample = run.report.link_refusal_samples[0]
    assert (sample.record_id, sample.code, sample.contract) == (
        "bad",
        "LINK_KEY_INVALID",
        CONTRACT,
    )


def test_a_missing_repository_emits_no_edge_and_no_refusal() -> None:
    run = run_source(_alert_source(), [_alert("none", ""), _alert("gone", None)])
    assert run.edges("securesRepository") == []
    assert run.report.link_refusals == 0


def test_no_secret_material_reaches_a_record_or_a_refusal_sample() -> None:
    run = run_source(
        _alert_source(),
        [
            _alert(
                "with-credentials",
                f"https://ci-bot:{SECRET}@github.com/acme/widgets.git",
                note=f"token {SECRET}",
            ),
            _alert("refused", f"{SECRET} is not a repository"),
        ],
    )
    assert run.report.link_refusals == 1
    assert [str(e.target) for e in run.edges("securesRepository")] == [
        "linkkey:secret-repo-reference:repository:github.com/acme/widgets"
    ]
    assert SECRET not in run.text()


def test_the_served_resource_carries_the_edge() -> None:
    served = served_sources("lgtm_mcp")["lgtm-alerts"]
    assert [(e.contract, e.role, e.target_field) for e in served.edges] == [
        (CONTRACT, "reference", "annotations.repository_url")
    ]
    run = run_source(served, [_alert("a1", "https://github.com/acme/widgets")])
    assert len(run.edges("securesRepository")) == 1
