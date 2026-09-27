"""Tests for hummbl-primitives Cloudflare Pages edge build."""

import json
from pathlib import Path
import re
import pytest

ROOT = Path(__file__).resolve().parent.parent
PUBLIC_DIR = ROOT / "public"
API_DIR = PUBLIC_DIR / "api"


def test_build_site_artifacts():
    index_html = PUBLIC_DIR / "index.html"
    assert index_html.exists(), "public/index.html must exist"
    content = index_html.read_text(encoding="utf-8")
    assert "<!DOCTYPE html>" in content
    assert "HUMMBL Primitives Studio" in content
    assert "4-Primitive System" in content
    assert "README.md" in content


def test_zero_external_dependencies():
    index_html = PUBLIC_DIR / "index.html"
    content = index_html.read_text(encoding="utf-8")

    # Assert no external scripts or stylesheets loaded via CDN or http(s)
    external_scripts = re.findall(r'<script[^>]+src=["\'](http[s]?://[^"\']+)["\']', content)
    external_links = re.findall(r'<link[^>]+href=["\'](http[s]?://[^"\']+)["\']', content)

    assert not external_scripts, f"External scripts found: {external_scripts}"
    assert not external_links, f"External stylesheets found: {external_links}"


def test_api_primitives_json():
    json_path = API_DIR / "primitives.json"
    assert json_path.exists(), "public/api/primitives.json must exist"
    raw = json_path.read_text(encoding="utf-8")
    assert raw.endswith("\n"), "Must terminate with trailing newline"
    data = json.loads(raw)
    assert len(data) == 4
    filenames = [p["filename"] for p in data]
    assert filenames == ["README.md", "LICENSE", "VERSION", "AGENTS.md"]


def test_api_validation_pipeline_json():
    json_path = API_DIR / "validation_pipeline.json"
    assert json_path.exists(), "public/api/validation_pipeline.json must exist"
    raw = json_path.read_text(encoding="utf-8")
    assert raw.endswith("\n"), "Must terminate with trailing newline"
    data = json.loads(raw)
    assert len(data) == 4
    phases = [p["phase"] for p in data]
    assert phases == [1, 2, 3, 4]


def test_api_fleet_primitives_json():
    json_path = API_DIR / "fleet_primitives.json"
    assert json_path.exists(), "public/api/fleet_primitives.json must exist"
    raw = json_path.read_text(encoding="utf-8")
    assert raw.endswith("\n"), "Must terminate with trailing newline"
    data = json.loads(raw)
    assert len(data) >= 5
    ids = [f["id"] for f in data]
    assert "P1" in ids
    assert "P2" in ids
    assert "P3" in ids


def test_api_compliance_schema_json():
    json_path = API_DIR / "compliance_schema.json"
    assert json_path.exists(), "public/api/compliance_schema.json must exist"
    raw = json_path.read_text(encoding="utf-8")
    assert raw.endswith("\n"), "Must terminate with trailing newline"
    data = json.loads(raw)
    assert data["$schema"] == "https://json-schema.org/draft/2020-12/schema"
    assert "required" in data


def test_wrangler_config():
    wrangler_toml = ROOT / "wrangler.toml"
    assert wrangler_toml.exists(), "wrangler.toml must exist"
    content = wrangler_toml.read_text(encoding="utf-8")
    assert 'name = "hummbl-primitives"' in content
    assert 'pages_build_output_dir = "public"' in content
    assert content.endswith("\n")
