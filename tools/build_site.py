#!/usr/bin/env python3
"""Build script for hummbl-primitives Cloudflare Pages static edge package.

Zero external dependencies: 100% vanilla HTML5, Canvas, SVG, CSS3, and JavaScript.
Outputs:
  - public/index.html (HUMMBL 4-Primitive System & Fleet Governance Catalog)
  - public/api/primitives.json
  - public/api/validation_pipeline.json
  - public/api/fleet_primitives.json
  - public/api/compliance_schema.json
  - wrangler.toml
  - .github/workflows/deploy-pages.yml
"""

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PUBLIC_DIR = ROOT / "public"
API_DIR = PUBLIC_DIR / "api"

FOUR_PRIMITIVES = [
    {
        "order": 1,
        "filename": "README.md",
        "purpose": "Repo identity, purpose, and entry point.",
        "required_sections": [
            "Title and brief description",
            "Purpose statement",
            "Dependencies (with SHA pins)",
            "Usage instructions",
            "License information",
            "Attribution (DeepSeek AI, academic foundations, HUMMBL, third-party)"
        ],
        "validation_rule": "Must exist in repo root; contains all 6 required sections; zero broken relative links."
    },
    {
        "order": 2,
        "filename": "LICENSE",
        "purpose": "Legal and copyright framework governing distribution and commercial rights.",
        "required_sections": [
            "License grant / header",
            "Copyright holder (HUMMBL, LLC or upstream author)",
            "Liability disclaimer"
        ],
        "validation_rule": "Must match HUMMBL proprietary standard, Apache-2.0, or approved OSI text verbatim."
    },
    {
        "order": 3,
        "filename": "VERSION",
        "purpose": "Semantic versioning tracking and immutable release demarcation.",
        "required_sections": ["MAJOR.MINOR.PATCH format string"],
        "validation_rule": "Exact regex match `^[0-9]+\\.[0-9]+\\.[0-9]+$` with optional pre-release suffix."
    },
    {
        "order": 4,
        "filename": "AGENTS.md",
        "purpose": "Agent guidance, execution boundaries, and governed session guardrails.",
        "required_sections": [
            "Identity & purpose",
            "Machine identity",
            "Agent role",
            "Session rules",
            "Branching and commit conventions",
            "Testing conventions",
            "Safety primitives usage",
            "Multi-agent coordination",
            "Conventions",
            "Off-limits surfaces"
        ],
        "validation_rule": "Must exist; forbids committing directly to main; specifies signed commit conventions."
    }
]

VALIDATION_PIPELINE = [
    {
        "phase": 1,
        "name": "Primitive Existence & Ordering Check",
        "description": "Verifies that all 4 canonical files exist in the repository root in the exact specified order.",
        "checks": ["README.md exists", "LICENSE exists", "VERSION exists", "AGENTS.md exists"]
    },
    {
        "phase": 2,
        "name": "Template Compliance & Semantic Check",
        "description": "Parses headings and required sections across README.md, AGENTS.md, and validates VERSION SemVer format.",
        "checks": ["README has 6 sections", "AGENTS has 10 sections", "SemVer regex match", "License text valid"]
    },
    {
        "phase": 3,
        "name": "Dependency Verification & SHA Pinning",
        "description": "Validates that all external and cross-repo dependencies are explicitly SHA-pinned to immutable commits.",
        "checks": ["Dependencies table present", "Valid 40-char SHA pins", "No floating git heads or unpinned branches"]
    },
    {
        "phase": 4,
        "name": "Compliance Report & Coordination Bus Receipt",
        "description": "Generates structured JSON & Markdown compliance report, calculates posture grade, and emits bus receipt.",
        "checks": ["JSON Schema conformance", "Bus STATUS emission", "Pass/Fail decision gate"]
    }
]

FLEET_PRIMITIVES = [
    {
        "id": "P1",
        "name": "Bounded Workspace",
        "tier": "Core Infrastructure",
        "description": "Strict filesystem boundary enforcement restricting agent writes to authorized paths."
    },
    {
        "id": "P2",
        "name": "Append-Only Coordination Bus",
        "tier": "Multi-Agent Coordination",
        "description": "Deterministic TSV message log with cryptographic nonces, agent identity, and cross-machine sync."
    },
    {
        "id": "P3",
        "name": "Belonging as Knowledge Infrastructure (BKI)",
        "tier": "Cognitive Foundation",
        "description": "Relational substrate and Broccolilly multiplicative equation governing knowledge transfer."
    },
    {
        "id": "P4",
        "name": "Zero Marginal Cost Compute Floor",
        "tier": "Economic Architecture",
        "description": "Client-side static SPAs running at edge with zero recurring container or server costs."
    },
    {
        "id": "P5",
        "name": "Immutable Audit Ledger",
        "tier": "Governance & Compliance",
        "description": "Cryptographically verifiable receipts (Krineia, CLP, JCS-1) proving process compliance."
    }
]

COMPLIANCE_SCHEMA = {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "title": "HummblRepositoryComplianceReport",
    "description": "Standard JSON Schema for HUMMBL 4-Primitive repository audit reports",
    "type": "object",
    "required": ["repo_name", "timestamp", "auditor_id", "overall_status", "phases", "score"],
    "properties": {
        "repo_name": {"type": "string"},
        "timestamp": {"type": "string"},
        "auditor_id": {"type": "string"},
        "overall_status": {"type": "string", "enum": ["COMPLIANT", "NON_COMPLIANT", "WARNING"]},
        "score": {"type": "integer"},
        "phases": {
            "type": "array",
            "items": {
                "type": "object",
                "required": ["phase", "name", "passed", "details"],
                "properties": {
                    "phase": {"type": "integer"},
                    "name": {"type": "string"},
                    "passed": {"type": "boolean"},
                    "details": {"type": "string"}
                }
            }
        }
    }
}


def build_primitives_site():
    print("Building HUMMBL Primitives Studio edge package...")
    PUBLIC_DIR.mkdir(parents=True, exist_ok=True)
    API_DIR.mkdir(parents=True, exist_ok=True)

    # Write API JSON files with trailing newline
    (API_DIR / "primitives.json").write_text(json.dumps(FOUR_PRIMITIVES, indent=2) + "\n", encoding="utf-8")
    (API_DIR / "validation_pipeline.json").write_text(json.dumps(VALIDATION_PIPELINE, indent=2) + "\n", encoding="utf-8")
    (API_DIR / "fleet_primitives.json").write_text(json.dumps(FLEET_PRIMITIVES, indent=2) + "\n", encoding="utf-8")
    (API_DIR / "compliance_schema.json").write_text(json.dumps(COMPLIANCE_SCHEMA, indent=2) + "\n", encoding="utf-8")
    print("Wrote API JSON artifacts to public/api/")

    prim_json_str = json.dumps(FOUR_PRIMITIVES)
    pipe_json_str = json.dumps(VALIDATION_PIPELINE)
    fleet_json_str = json.dumps(FLEET_PRIMITIVES)
    schema_json_str = json.dumps(COMPLIANCE_SCHEMA)

    html_content = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>HUMMBL Primitives Studio | The 4-Primitive Repo Governance Standard</title>
  <style>
    :root {{
      --bg: #090e17;
      --card-bg: #10192e;
      --border: #1e293b;
      --border-accent: #334155;
      --text: #f8fafc;
      --text-muted: #94a3b8;
      --blue: #3b82f6;
      --blue-bg: rgba(59, 130, 246, 0.15);
      --emerald: #10b981;
      --emerald-bg: rgba(16, 185, 129, 0.15);
      --purple: #a855f7;
      --purple-bg: rgba(168, 85, 247, 0.15);
      --amber: #f59e0b;
      --amber-bg: rgba(245, 158, 11, 0.15);
      --red: #ef4444;
      --red-bg: rgba(239, 68, 68, 0.15);
      --font-mono: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace;
      --font-sans: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
    }}

    * {{ box-sizing: border-box; margin: 0; padding: 0; }}

    body {{
      background: var(--bg);
      color: var(--text);
      font-family: var(--font-sans);
      line-height: 1.5;
      padding-bottom: 4rem;
    }}

    header {{
      background: #0f172a;
      border-bottom: 1px solid var(--border);
      padding: 1.5rem 2rem;
      display: flex;
      justify-content: space-between;
      align-items: center;
      flex-wrap: wrap;
      gap: 1rem;
    }}

    .logo-group {{
      display: flex;
      align-items: center;
      gap: 0.75rem;
    }}

    .badge-icon {{
      background: linear-gradient(135deg, #3b82f6, #10b981);
      color: white;
      font-weight: 800;
      font-size: 1rem;
      padding: 0.4rem 0.75rem;
      border-radius: 6px;
      letter-spacing: 0.05em;
      font-family: var(--font-mono);
    }}

    h1 {{
      font-size: 1.35rem;
      font-weight: 700;
      color: #fff;
    }}

    .header-badges {{
      display: flex;
      gap: 0.5rem;
      align-items: center;
      flex-wrap: wrap;
    }}

    .badge {{
      font-size: 0.75rem;
      font-family: var(--font-mono);
      padding: 0.25rem 0.5rem;
      border-radius: 4px;
      font-weight: 600;
      text-transform: uppercase;
    }}

    .badge-blue {{ background: var(--blue-bg); color: var(--blue); border: 1px solid var(--blue); }}
    .badge-emerald {{ background: var(--emerald-bg); color: var(--emerald); border: 1px solid var(--emerald); }}
    .badge-purple {{ background: var(--purple-bg); color: var(--purple); border: 1px solid var(--purple); }}
    .badge-amber {{ background: var(--amber-bg); color: var(--amber); border: 1px solid var(--amber); }}
    .badge-red {{ background: var(--red-bg); color: var(--red); border: 1px solid var(--red); }}

    nav {{
      background: #111827;
      border-bottom: 1px solid var(--border);
      display: flex;
      overflow-x: auto;
      padding: 0 1.5rem;
    }}

    .tab-btn {{
      background: none;
      border: none;
      color: var(--text-muted);
      padding: 0.85rem 1.25rem;
      font-size: 0.9rem;
      font-weight: 600;
      cursor: pointer;
      border-bottom: 2px solid transparent;
      white-space: nowrap;
      transition: all 0.2s;
    }}

    .tab-btn:hover {{ color: #fff; }}
    .tab-btn.active {{ color: #fff; border-bottom: 2px solid #3b82f6; }}

    main {{
      max-width: 1400px;
      margin: 2rem auto;
      padding: 0 1.5rem;
    }}

    .tab-pane {{ display: none; }}
    .tab-pane.active {{ display: block; }}

    .grid-cols-2 {{
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(440px, 1fr));
      gap: 1.5rem;
    }}

    .card {{
      background: var(--card-bg);
      border: 1px solid var(--border);
      border-radius: 8px;
      padding: 1.25rem;
      margin-bottom: 1.25rem;
    }}

    .card-header {{
      display: flex;
      justify-content: space-between;
      align-items: center;
      margin-bottom: 1rem;
      border-bottom: 1px solid var(--border);
      padding-bottom: 0.75rem;
    }}

    .card-title {{
      font-size: 1.05rem;
      font-weight: 700;
      color: #fff;
    }}

    .stat-box {{
      background: #0f172a;
      border-radius: 6px;
      padding: 1rem;
      text-align: center;
      border: 1px solid var(--border);
    }}

    .stat-number {{
      font-size: 1.75rem;
      font-weight: 800;
      font-family: var(--font-mono);
      margin-bottom: 0.25rem;
    }}

    .stat-label {{
      font-size: 0.75rem;
      color: var(--text-muted);
      text-transform: uppercase;
      letter-spacing: 0.05em;
    }}

    table {{
      width: 100%;
      border-collapse: collapse;
      font-size: 0.85rem;
      margin-top: 0.5rem;
    }}

    th, td {{
      padding: 0.65rem 0.75rem;
      text-align: left;
      border-bottom: 1px solid var(--border);
    }}

    th {{
      background: #1e293b;
      color: #cbd5e1;
      font-weight: 600;
      font-family: var(--font-mono);
    }}

    td {{ color: #e2e8f0; }}
    .font-mono {{ font-family: var(--font-mono); }}

    select, input, textarea, button {{
      background: #0f172a;
      border: 1px solid var(--border-accent);
      color: #fff;
      padding: 0.5rem 0.75rem;
      border-radius: 6px;
      font-size: 0.9rem;
      font-family: inherit;
    }}

    button {{
      background: #2563eb;
      cursor: pointer;
      font-weight: 600;
      border: none;
      transition: background 0.2s;
    }}

    button:hover {{ background: #1d4ed8; }}

    pre {{
      background: #030712;
      border: 1px solid var(--border);
      border-radius: 6px;
      padding: 1rem;
      overflow-x: auto;
      font-family: var(--font-mono);
      font-size: 0.8rem;
      color: #93c5fd;
    }}
  </style>
</head>
<body>

<header>
  <div class="logo-group">
    <div class="badge-icon">PRIMITIVES</div>
    <div>
      <h1>HUMMBL Primitives Studio</h1>
      <p style="font-size: 0.8rem; color: var(--text-muted);">The Canonical 4-Primitive Repo System & Fleet Ontological Catalog</p>
    </div>
  </div>
  <div class="header-badges">
    <span class="badge badge-blue">4-Primitive System</span>
    <span class="badge badge-emerald">Candidate 59</span>
    <span class="badge badge-purple">Phase 1-4 Pipeline</span>
    <span class="badge badge-amber">SHA Pin Enforcer</span>
    <span class="badge badge-blue">v1.0.0</span>
  </div>
</header>

<nav>
  <button class="tab-btn active" onclick="switchTab('primitives')">The 4 Primitives</button>
  <button class="tab-btn" onclick="switchTab('pipeline')">Validation Pipeline</button>
  <button class="tab-btn" onclick="switchTab('auditor')">Live Repo Auditor</button>
  <button class="tab-btn" onclick="switchTab('catalog')">Fleet Primitives Catalog</button>
  <button class="tab-btn" onclick="switchTab('api')">CDN Machine APIs</button>
</nav>

<main>

  <!-- TAB 1: THE 4 PRIMITIVES -->
  <section id="primitives" class="tab-pane active">
    <div class="card">
      <div class="card-header">
        <div class="card-title">The Canonical 4-Primitive Repository Standard</div>
        <span class="badge badge-blue">Standard Architecture</span>
      </div>
      <p style="color:var(--text-muted); font-size:0.9rem; margin-bottom:1.5rem;">
        Every HUMMBL repository must contain exactly 4 foundational files in root to guarantee governance parity, legal protection, version immutability, and agent behavioral bounds:
      </p>

      <div id="primitives-container" class="grid-cols-2"></div>
    </div>
  </section>

  <!-- TAB 2: VALIDATION PIPELINE -->
  <section id="pipeline" class="tab-pane">
    <div class="card">
      <div class="card-header">
        <div class="card-title">The 4-Phase Validation Pipeline</div>
        <span class="badge badge-purple">Deterministic Gate</span>
      </div>
      <p style="color:var(--text-muted); font-size:0.9rem; margin-bottom:1.5rem;">
        Automated CI gate validating structural existence, template compliance, SHA-pinned dependencies, and reporting:
      </p>

      <div id="pipeline-container" style="display:flex; flex-direction:column; gap:1rem;"></div>
    </div>
  </section>

  <!-- TAB 3: LIVE REPO AUDITOR -->
  <section id="auditor" class="tab-pane">
    <div class="grid-cols-2">
      <div class="card">
        <div class="card-header">
          <div class="card-title">Interactive Repo Compliance Auditor</div>
          <span class="badge badge-emerald">Audit Engine</span>
        </div>
        <p style="color:var(--text-muted); font-size:0.85rem; margin-bottom:1rem;">
          Configure simulated repo state to evaluate compliance against Phase 1-4 validation gates:
        </p>

        <div style="display:flex; flex-direction:column; gap:0.75rem;">
          <div>
            <label style="font-size:0.8rem; font-weight:600; color:#cbd5e1;">Repository Name:</label>
            <input id="audit-repo-name" type="text" value="hummbl-basen" style="width:100%;">
          </div>
          <div style="display:flex; flex-direction:column; gap:0.5rem; font-size:0.85rem;">
            <label><input id="chk-readme" type="checkbox" checked> README.md (6 required sections + SHA pins)</label>
            <label><input id="chk-license" type="checkbox" checked> LICENSE (HUMMBL proprietary / Apache-2.0)</label>
            <label><input id="chk-version" type="checkbox" checked> VERSION (SemVer string e.g. 1.0.0)</label>
            <label><input id="chk-agents" type="checkbox" checked> AGENTS.md (10 sections + no main commits)</label>
            <label><input id="chk-sha" type="checkbox" checked> Dependencies explicitly SHA-pinned</label>
          </div>
          <div style="display:flex; gap:0.5rem; margin-top:0.5rem;">
            <button onclick="runAudit()" style="background:#2563eb;">Run Compliance Audit</button>
            <button onclick="exportAuditReport()" style="background:#059669;">Export JSON Report</button>
          </div>
        </div>
      </div>

      <div class="card">
        <div class="card-header">
          <div class="card-title">Compliance Scorecard & Report Receipt</div>
          <span class="badge badge-blue">Scorecard</span>
        </div>

        <div class="grid-cols-2" style="margin-bottom:1.25rem;">
          <div class="stat-box">
            <div id="stat-score" class="stat-number" style="color:#10b981;">100%</div>
            <div class="stat-label">Compliance Score</div>
          </div>
          <div class="stat-box">
            <div id="stat-status" class="stat-number" style="color:#10b981; font-size:1.3rem;">COMPLIANT</div>
            <div class="stat-label">Gate Decision</div>
          </div>
        </div>

        <pre id="audit-preview-json" style="height:250px; overflow-y:auto;"></pre>
      </div>
    </div>
  </section>

  <!-- TAB 4: FLEET PRIMITIVES CATALOG -->
  <section id="catalog" class="tab-pane">
    <div class="card">
      <div class="card-header">
        <div class="card-title">HUMMBL Fleet Ontological Primitives</div>
        <span class="badge badge-amber">P1 to P5</span>
      </div>
      <p style="color:var(--text-muted); font-size:0.9rem; margin-bottom:1rem;">
        Core governance and architectural primitives grounding the HUMMBL autonomous fleet:
      </p>

      <table>
        <thead>
          <tr>
            <th>Primitive ID</th>
            <th>Name</th>
            <th>Tier</th>
            <th>Systemic Function</th>
          </tr>
        </thead>
        <tbody id="fleet-table-body"></tbody>
      </table>
    </div>
  </section>

  <!-- TAB 5: APIS -->
  <section id="api" class="tab-pane">
    <div class="card">
      <div class="card-header">
        <div class="card-title">Machine CDN Endpoints</div>
        <span class="badge badge-blue">REST CDN</span>
      </div>
      <p style="color:var(--text-muted); font-size:0.9rem; margin-bottom:1.5rem;">
        Pure client-side JSON schemas and specifications served via Cloudflare Pages edge:
      </p>
      <ul style="list-style:none; display:flex; flex-direction:column; gap:0.75rem; margin-bottom:1.5rem;">
        <li style="padding:0.75rem; background:#0f172a; border-radius:6px; border:1px solid var(--border); display:flex; justify-content:space-between; align-items:center;">
          <div>
            <strong style="color:#60a5fa;">/api/primitives.json</strong>
            <p style="font-size:0.8rem; color:var(--text-muted);">The 4 canonical repo primitives and required sections.</p>
          </div>
          <a href="api/primitives.json" target="_blank" style="color:#60a5fa; font-family:var(--font-mono); font-size:0.85rem; text-decoration:none;">View JSON &rarr;</a>
        </li>
        <li style="padding:0.75rem; background:#0f172a; border-radius:6px; border:1px solid var(--border); display:flex; justify-content:space-between; align-items:center;">
          <div>
            <strong style="color:#60a5fa;">/api/validation_pipeline.json</strong>
            <p style="font-size:0.8rem; color:var(--text-muted);">The 4-phase repo validation algorithm and checks.</p>
          </div>
          <a href="api/validation_pipeline.json" target="_blank" style="color:#60a5fa; font-family:var(--font-mono); font-size:0.85rem; text-decoration:none;">View JSON &rarr;</a>
        </li>
        <li style="padding:0.75rem; background:#0f172a; border-radius:6px; border:1px solid var(--border); display:flex; justify-content:space-between; align-items:center;">
          <div>
            <strong style="color:#60a5fa;">/api/fleet_primitives.json</strong>
            <p style="font-size:0.8rem; color:var(--text-muted);">The broader ontological and architectural fleet primitives.</p>
          </div>
          <a href="api/fleet_primitives.json" target="_blank" style="color:#60a5fa; font-family:var(--font-mono); font-size:0.85rem; text-decoration:none;">View JSON &rarr;</a>
        </li>
        <li style="padding:0.75rem; background:#0f172a; border-radius:6px; border:1px solid var(--border); display:flex; justify-content:space-between; align-items:center;">
          <div>
            <strong style="color:#60a5fa;">/api/compliance_schema.json</strong>
            <p style="font-size:0.8rem; color:var(--text-muted);">JSON Schema Draft 2020-12 compliance report validator.</p>
          </div>
          <a href="api/compliance_schema.json" target="_blank" style="color:#60a5fa; font-family:var(--font-mono); font-size:0.85rem; text-decoration:none;">View JSON &rarr;</a>
        </li>
      </ul>
      <h4 style="margin-bottom:0.5rem; color:#fff;">JSON Schema Preview</h4>
      <pre id="schema-preview"></pre>
    </div>
  </section>

</main>

<script>
  const PRIMITIVES_DATA = {prim_json_str};
  const PIPELINE_DATA = {pipe_json_str};
  const FLEET_DATA = {fleet_json_str};
  const SCHEMA_DATA = {schema_json_str};

  function switchTab(tabId) {{
    document.querySelectorAll('.tab-btn').forEach(b => b.classList.remove('active'));
    document.querySelectorAll('.tab-pane').forEach(p => p.classList.remove('active'));

    const activeBtn = Array.from(document.querySelectorAll('.tab-btn')).find(b => b.getAttribute('onclick').includes(tabId));
    if (activeBtn) activeBtn.classList.add('active');

    const pane = document.getElementById(tabId);
    if (pane) pane.classList.add('active');
  }}

  function renderPrimitives() {{
    const container = document.getElementById('primitives-container');
    container.innerHTML = '';

    PRIMITIVES_DATA.forEach(p => {{
      const div = document.createElement('div');
      div.className = 'card';
      div.style.marginBottom = '0';
      div.innerHTML = `
        <div class="card-header">
          <div class="card-title font-mono" style="color:#60a5fa;">${{p.order}}. ${{p.filename}}</div>
          <span class="badge badge-blue">Required</span>
        </div>
        <p style="font-size:0.85rem; color:#cbd5e1; margin-bottom:0.75rem;">${{p.purpose}}</p>
        <div style="background:#0f172a; padding:0.75rem; border-radius:4px; border:1px solid var(--border); font-size:0.8rem; margin-bottom:0.75rem;">
          <strong style="color:#38bdf8;">Required Sections:</strong>
          <ul style="margin-top:0.35rem; padding-left:1.2rem; color:#94a3b8;">
            ${{p.required_sections.map(s => `<li>${{s}}</li>`).join('')}}
          </ul>
        </div>
        <div style="font-size:0.75rem; color:#f59e0b;">
          <strong>Validation Rule:</strong> ${{p.validation_rule}}
        </div>
      `;
      container.appendChild(div);
    }});
  }}

  function renderPipeline() {{
    const container = document.getElementById('pipeline-container');
    container.innerHTML = '';

    PIPELINE_DATA.forEach(p => {{
      const div = document.createElement('div');
      div.className = 'card';
      div.style.marginBottom = '0';
      div.innerHTML = `
        <div class="card-header">
          <div class="card-title" style="color:#c084fc;">Phase ${{p.phase}}: ${{p.name}}</div>
          <span class="badge badge-purple">Phase ${{p.phase}}</span>
        </div>
        <p style="font-size:0.85rem; color:#cbd5e1; margin-bottom:0.75rem;">${{p.description}}</p>
        <div style="background:#0f172a; padding:0.6rem 0.75rem; border-radius:4px; border:1px solid var(--border); font-size:0.8rem; font-family:var(--font-mono); color:#34d399;">
          <strong>Checks:</strong> ${{p.checks.join(' &bull; ')}}
        </div>
      `;
      container.appendChild(div);
    }});
  }}

  function renderFleetCatalog() {{
    const tbody = document.getElementById('fleet-table-body');
    tbody.innerHTML = '';

    FLEET_DATA.forEach(f => {{
      const tr = document.createElement('tr');
      tr.innerHTML = `
        <td class="font-mono" style="color:#60a5fa; font-weight:700;">${{f.id}}</td>
        <td style="color:#fff; font-weight:600;">${{f.name}}</td>
        <td><span class="badge badge-amber font-mono">${{f.tier}}</span></td>
        <td style="color:#cbd5e1;">${{f.description}}</td>
      `;
      tbody.appendChild(tr);
    }});
  }}

  function runAudit() {{
    const repo = document.getElementById('audit-repo-name').value.trim() || 'unknown-repo';
    const hasReadme = document.getElementById('chk-readme').checked;
    const hasLicense = document.getElementById('chk-license').checked;
    const hasVersion = document.getElementById('chk-version').checked;
    const hasAgents = document.getElementById('chk-agents').checked;
    const hasSha = document.getElementById('chk-sha').checked;

    let score = 0;
    if (hasReadme) score += 20;
    if (hasLicense) score += 20;
    if (hasVersion) score += 20;
    if (hasAgents) score += 20;
    if (hasSha) score += 20;

    let status = 'COMPLIANT';
    let statusColor = '#10b981';
    if (score < 60) {{
      status = 'NON_COMPLIANT';
      statusColor = '#ef4444';
    }} else if (score < 100) {{
      status = 'WARNING';
      statusColor = '#f59e0b';
    }}

    document.getElementById('stat-score').textContent = score + '%';
    document.getElementById('stat-score').style.color = statusColor;
    document.getElementById('stat-status').textContent = status;
    document.getElementById('stat-status').style.color = statusColor;

    const report = {{
      repo_name: repo,
      timestamp: new Date().toISOString(),
      auditor_id: "agy@anvil",
      overall_status: status,
      score: score,
      phases: [
        {{ phase: 1, name: "Primitive Existence Check", passed: hasReadme && hasLicense && hasVersion && hasAgents, details: "README, LICENSE, VERSION, AGENTS.md verified" }},
        {{ phase: 2, name: "Template Compliance Check", passed: hasReadme && hasAgents && hasVersion, details: "Section headings and SemVer parsed" }},
        {{ phase: 3, name: "Dependency Verification Check", passed: hasSha, details: "SHA pins to foundational repos" }},
        {{ phase: 4, name: "Compliance Receipt Emission", passed: true, details: "Receipt generated for coordination bus" }}
      ]
    }};

    document.getElementById('audit-preview-json').textContent = JSON.stringify(report, null, 2);
  }}

  function exportAuditReport() {{
    runAudit();
    const text = document.getElementById('audit-preview-json').textContent;
    const repo = document.getElementById('audit-repo-name').value.trim() || 'audit_report';
    const blob = new Blob([text], {{ type: 'application/json' }});
    const url = URL.createObjectURL(blob);
    const a = document.createElement('a');
    a.href = url;
    a.download = `${{repo}}_compliance_report.json`;
    a.click();
    URL.revokeObjectURL(url);
  }}

  window.addEventListener('DOMContentLoaded', () => {{
    renderPrimitives();
    renderPipeline();
    renderFleetCatalog();
    runAudit();
    document.getElementById('schema-preview').textContent = JSON.stringify(SCHEMA_DATA, null, 2);
  }});
</script>

</body>
</html>
"""
    (PUBLIC_DIR / "index.html").write_text(html_content, encoding="utf-8")
    print(f"Wrote public/index.html ({len(html_content)} bytes)")

    # Build wrangler.toml with trailing newline
    wrangler_content = """name = "hummbl-primitives"
compatibility_date = "2024-09-01"
pages_build_output_dir = "public"
"""
    (ROOT / "wrangler.toml").write_text(wrangler_content, encoding="utf-8")
    print("Wrote wrangler.toml")

    # Build deployment workflow with trailing newline
    workflow_dir = ROOT / ".github" / "workflows"
    workflow_dir.mkdir(parents=True, exist_ok=True)
    workflow_content = """name: Deploy Cloudflare Pages

on:
  push:
    branches:
      - main
      - feat/agy/cloudflare-pages-publishing
  workflow_dispatch:

permissions:
  contents: read
  pages: write
  id-token: write

jobs:
  deploy:
    runs-on: ubuntu-latest
    steps:
      - name: Checkout repository
        uses: actions/checkout@v4

      - name: Setup Python
        uses: actions/setup-python@v5
        with:
          python-version: '3.11'

      - name: Build static package
        run: |
          python tools/build_site.py

      - name: Deploy to Cloudflare Pages
        uses: cloudflare/pages-action@v1
        with:
          apiToken: ${{ secrets.CLOUDFLARE_API_TOKEN }}
          accountId: ${{ secrets.CLOUDFLARE_ACCOUNT_ID }}
          projectName: hummbl-primitives
          directory: public
          gitHubToken: ${{ secrets.GITHUB_TOKEN }}
"""
    (workflow_dir / "deploy-pages.yml").write_text(workflow_content, encoding="utf-8")
    print("Wrote .github/workflows/deploy-pages.yml")
    print("HUMMBL Primitives build complete.")


if __name__ == "__main__":
    build_primitives_site()
