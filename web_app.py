#!/usr/bin/env python3
"""Simple local web UI for MARVEL AI Initiative (J.A.R.V.I.S. + 10 sub-agents).

No external Python dependencies. Uses local Ollama via the existing marvel_ai package.
"""

from __future__ import annotations

import json
import os
from http import HTTPStatus
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlparse

from marvel_ai.agents import AGENTS
from marvel_ai.llm import LLMConfig
from marvel_ai.orchestrator import JarvisOrchestrator

HOST = os.getenv("MARVEL_AI_WEB_HOST", "127.0.0.1")
PORT = int(os.getenv("MARVEL_AI_WEB_PORT", "8000"))


def get_orchestrator(model: str | None = None) -> JarvisOrchestrator:
    config = LLMConfig.from_env()
    if model:
        config.model = model
    return JarvisOrchestrator(config)


INDEX_HTML = r"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1" />
  <title>MARVEL AI Initiative - Local Multi-Agent AI</title>
  <style>
    :root { --bg:#0b1020; --panel:#141a2e; --panel2:#10162a; --text:#eef2ff; --muted:#aab3d1; --accent:#e11d48; --accent2:#3b82f6; --line:#27304f; }
    * { box-sizing: border-box; }
    body { margin:0; font-family: Inter, Segoe UI, Arial, sans-serif; background:linear-gradient(180deg,#0b1020,#0a0f1d); color:var(--text); }
    .wrap { max-width: 1200px; margin: 0 auto; padding: 20px; }
    .hero { display:flex; gap:16px; align-items:flex-start; justify-content:space-between; flex-wrap:wrap; margin-bottom:16px; }
    .title h1 { margin:0; font-size: 28px; letter-spacing:0.4px; }
    .title p { margin:6px 0 0; color:var(--muted); }
    .badge { display:inline-block; padding:6px 10px; border:1px solid #3a456f; border-radius:999px; color:#dbe4ff; font-size:12px; background:#111833; }
    .grid { display:grid; grid-template-columns: 320px 1fr; gap:16px; }
    @media (max-width: 900px){ .grid{ grid-template-columns: 1fr; } }
    .card { background:rgba(20,26,46,.95); border:1px solid var(--line); border-radius:14px; padding:14px; }
    .card h2 { margin:0 0 10px; font-size:15px; color:#dbe4ff; }
    .status { font-size:13px; color:var(--muted); line-height:1.5; white-space:pre-wrap; }
    .agents { display:flex; flex-direction:column; gap:8px; max-height:52vh; overflow:auto; padding-right:4px; }
    .agent { border:1px solid #2a355c; background:var(--panel2); border-radius:10px; padding:10px; cursor:pointer; }
    .agent:hover { border-color:#4b5ea3; }
    .agent.active { border-color:var(--accent2); box-shadow:0 0 0 1px rgba(59,130,246,.35) inset; }
    .agent .name { font-weight:700; font-size:13px; }
    .agent .role { font-size:12px; color:var(--muted); margin-top:4px; line-height:1.35; }
    .controls { display:flex; gap:10px; flex-wrap:wrap; margin-bottom:10px; }
    select,input,button,textarea { font: inherit; }
    select,input,textarea { background:#0f1528; color:var(--text); border:1px solid #33406a; border-radius:10px; padding:10px 12px; }
    button { background:var(--accent2); color:white; border:none; border-radius:10px; padding:10px 14px; font-weight:600; cursor:pointer; }
    button.secondary { background:#243055; }
    button:disabled { opacity:.6; cursor:not-allowed; }
    .chat { height: 52vh; overflow:auto; padding:12px; background:#0d1325; border:1px solid var(--line); border-radius:12px; }
    .msg { margin-bottom:12px; padding:12px; border-radius:10px; border:1px solid #273153; }
    .msg.user { background:#16203d; }
    .msg.ai { background:#121a31; }
    .meta { font-size:12px; color:#9fb0e8; margin-bottom:6px; }
    .content { white-space:pre-wrap; line-height:1.5; font-size:14px; }
    .composer { margin-top:10px; display:grid; gap:10px; }
    textarea { width:100%; min-height:100px; resize:vertical; }
    .row { display:flex; gap:10px; flex-wrap:wrap; align-items:center; }
    .small { font-size:12px; color:var(--muted); }
    .footer { margin-top:12px; color:var(--muted); font-size:12px; }
    code { background:#0f1528; padding:2px 6px; border-radius:6px; border:1px solid #2b365f; }
  </style>
</head>
<body>
  <div class="wrap">
    <div class="hero">
      <div class="title">
        <h1>MARVEL AI Initiative</h1>
        <p>Main AI: <strong>J.A.R.V.I.S.</strong> (orchestrator) + 10 local sub-agents. Runs locally with Ollama.</p>
      </div>
      <div class="badge">No API key • Local-first • Multi-agent</div>
    </div>

    <div class="grid">
      <div class="card">
        <h2>Agents (click to force-select)</h2>
        <div id="agents" class="agents"></div>
        <div style="margin-top:10px" class="row">
          <button class="secondary" id="autoBtn">Auto-route (J.A.R.V.I.S.)</button>
        </div>
        <h2 style="margin-top:14px">Local status</h2>
        <div id="status" class="status">Checking...</div>
      </div>

      <div class="card">
        <div class="controls">
          <select id="agentSelect"></select>
          <input id="model" placeholder="Model (e.g. qwen3.5:4b)" style="min-width:220px" />
          <button class="secondary" id="statusBtn">Refresh status</button>
        </div>
        <div id="chat" class="chat">
          <div class="msg ai">
            <div class="meta">J.A.R.V.I.S. (Main AI)</div>
            <div class="content">Welcome. I can route your task to the best local sub-agent (F.R.I.D.A.Y., E.D.I.T.H., H.O.M.E.R., U.L.T.R.O.N. Review, H.E.R.B.I.E. QA, V.I.S.I.O.N. Analytics, K.A.R.E.N. Security, M.A.I.N.F.R.A.M.E. Support, D.U.M.-E. Protocol) or handle it myself.

Try: "Create a secure login plan", "Write Python code to parse CSV", or "Review this code for bugs".</div>
          </div>
        </div>
        <div class="composer">
          <textarea id="prompt" placeholder="Ask a task... (J.A.R.V.I.S. will route it automatically unless you select an agent)"></textarea>
          <div class="row">
            <button id="send">Send</button>
            <span class="small">Tip: first response may be slow while the local model loads.</span>
          </div>
        </div>
      </div>
    </div>

    <div class="footer">Run locally with <code>python web_app.py</code> then open <code>http://127.0.0.1:8000</code>. No API keys.</div>
  </div>

<script>
const agentsEl = document.getElementById('agents');
const agentSelect = document.getElementById('agentSelect');
const statusEl = document.getElementById('status');
const chatEl = document.getElementById('chat');
const promptEl = document.getElementById('prompt');
const sendBtn = document.getElementById('send');
const modelEl = document.getElementById('model');
let agents = [];
let selectedAgent = '';

function esc(s){ return (s||'').replace(/[&<>"]/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c])); }

function addMsg(meta, content, cls='ai'){
  const div = document.createElement('div');
  div.className = `msg ${cls}`;
  div.innerHTML = `<div class="meta">${esc(meta)}</div><div class="content">${esc(content)}</div>`;
  chatEl.appendChild(div);
  chatEl.scrollTop = chatEl.scrollHeight;
}

function renderAgents(){
  agentsEl.innerHTML = '';
  agentSelect.innerHTML = '<option value="">Auto-route (J.A.R.V.I.S. decides)</option>';
  for(const a of agents){
    const opt = document.createElement('option');
    opt.value = a.key; opt.textContent = `${a.name} (${a.key})`;
    agentSelect.appendChild(opt);

    const div = document.createElement('div');
    div.className = 'agent' + (selectedAgent===a.key ? ' active' : '');
    div.innerHTML = `<div class="name">${esc(a.name)}</div><div class="role">${esc(a.role)}</div>`;
    div.onclick = () => { selectedAgent = a.key; agentSelect.value = a.key; renderAgents(); };
    agentsEl.appendChild(div);
  }
  agentSelect.value = selectedAgent;
}

async function loadAgents(){
  const r = await fetch('/api/agents');
  const data = await r.json();
  agents = data.agents;
  modelEl.value = data.default_model || '';
  renderAgents();
}

async function loadStatus(){
  statusEl.textContent = 'Checking local Ollama...';
  try {
    const model = modelEl.value.trim();
    const r = await fetch('/api/status?model=' + encodeURIComponent(model));
    const data = await r.json();
    statusEl.textContent = `Provider: ${data.provider}\nModel: ${data.model}\nHost: ${data.host}\nStatus: ${data.status}`;
  } catch(e){
    statusEl.textContent = 'Status check failed: ' + e.message;
  }
}

async function send(){
  const message = promptEl.value.trim();
  if(!message) return;
  sendBtn.disabled = true;
  addMsg('You', message, 'user');
  promptEl.value = '';
  addMsg('System', 'Routing via J.A.R.V.I.S. and waiting for local model response...', 'ai');
  try {
    const r = await fetch('/api/chat', {
      method: 'POST',
      headers: {'Content-Type':'application/json'},
      body: JSON.stringify({ message, agent: selectedAgent, model: modelEl.value.trim() })
    });
    const data = await r.json();
    chatEl.lastChild.remove(); // remove waiting msg
    if(!r.ok){
      addMsg('Error', data.error || 'Request failed', 'ai');
    } else {
      addMsg(`J.A.R.V.I.S. routed to ${data.agent_name}`, `Reason: ${data.reason}\nModel: ${data.model}`, 'ai');
      addMsg(data.agent_name, data.response, 'ai');
    }
  } catch(e){
    chatEl.lastChild.remove();
    addMsg('Error', e.message, 'ai');
  } finally {
    sendBtn.disabled = false;
    promptEl.focus();
  }
}

agentSelect.onchange = () => { selectedAgent = agentSelect.value; renderAgents(); };
document.getElementById('autoBtn').onclick = () => { selectedAgent=''; agentSelect.value=''; renderAgents(); };
document.getElementById('statusBtn').onclick = loadStatus;
sendBtn.onclick = send;
promptEl.addEventListener('keydown', (e)=>{ if(e.key==='Enter' && (e.ctrlKey||e.metaKey)) send(); });

loadAgents().then(loadStatus).catch(e => { statusEl.textContent = 'Failed to load: ' + e.message; });
</script>
</body>
</html>
"""


class Handler(BaseHTTPRequestHandler):
    def _send_json(self, status: int, payload: dict) -> None:
        body = json.dumps(payload).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def _send_html(self, status: int, html: str) -> None:
        body = html.encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):  # noqa: N802
        parsed = urlparse(self.path)
        if parsed.path == "/":
            return self._send_html(HTTPStatus.OK, INDEX_HTML)
        if parsed.path == "/api/agents":
            cfg = LLMConfig.from_env()
            return self._send_json(
                HTTPStatus.OK,
                {
                    "default_model": cfg.model,
                    "agents": [
                        {"key": a.key, "name": a.name, "role": a.role, "file": a.file}
                        for a in AGENTS
                    ],
                },
            )
        if parsed.path == "/api/status":
            # optional ?model=
            model = None
            if parsed.query:
                for part in parsed.query.split("&"):
                    if part.startswith("model="):
                        model = part.split("=", 1)[1].strip() or None
                        from urllib.parse import unquote
                        model = unquote(model) if model else None
            cfg = LLMConfig.from_env()
            if model:
                cfg.model = model
            orch = get_orchestrator(cfg.model)
            return self._send_json(
                HTTPStatus.OK,
                {
                    "provider": cfg.provider,
                    "model": cfg.model,
                    "host": cfg.host,
                    "status": orch.status(),
                },
            )
        return self._send_json(HTTPStatus.NOT_FOUND, {"error": "Not found"})

    def do_POST(self):  # noqa: N802
        parsed = urlparse(self.path)
        if parsed.path != "/api/chat":
            return self._send_json(HTTPStatus.NOT_FOUND, {"error": "Not found"})
        try:
            length = int(self.headers.get("Content-Length", "0"))
            raw = self.rfile.read(length) if length else b"{}"
            data = json.loads(raw.decode("utf-8"))
            message = (data.get("message") or "").strip()
            agent = (data.get("agent") or "").strip() or None
            model = (data.get("model") or "").strip() or None
            if not message:
                return self._send_json(HTTPStatus.BAD_REQUEST, {"error": "Message is required"})

            orch = get_orchestrator(model)
            result = orch.ask(message, forced=agent)
            return self._send_json(HTTPStatus.OK, result)
        except Exception as e:
            return self._send_json(HTTPStatus.INTERNAL_SERVER_ERROR, {"error": str(e)})

    def log_message(self, format: str, *args):  # noqa: A003
        # quieter console
        print(f"[web] {self.address_string()} - {format % args}")


def main() -> None:
    server = ThreadingHTTPServer((HOST, PORT), Handler)
    print(f"MARVEL AI Initiative web UI running at http://{HOST}:{PORT}")
    print("Main AI: J.A.R.V.I.S. (auto-routes to 10 sub-agents)")
    print("Press Ctrl+C to stop.")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()
        print("\nStopped.")


if __name__ == "__main__":
    main()
