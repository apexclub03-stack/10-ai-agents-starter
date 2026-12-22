# MARVEL AI Initiative (Local Multi-Agent AI)

A **local, no-API-key** Marvel-comics-inspired AI project with:

- **1 Main AI:** `J.A.R.V.I.S.` (orchestrator)
- **10 Sub-AI Agents:** `F.R.I.D.A.Y.`, `E.D.I.T.H.`, `H.O.M.E.R.`, `U.L.T.R.O.N. Review`, `H.E.R.B.I.E. QA`, `V.I.S.I.O.N. Analytics`, `K.A.R.E.N. Security`, `M.A.I.N.F.R.A.M.E. Support`, `D.U.M.-E. Protocol`

You ask one question. **J.A.R.V.I.S. routes it to the right sub-agent** automatically.

> Fan-made project inspired by Marvel comics AI/robot/system names. Not affiliated with or endorsed by Marvel.

---

## Why people can use this easily

- ✅ Runs **locally** (private)
- ✅ **No API key** needed
- ✅ **Simple Web UI** (click and chat)
- ✅ **Terminal chat** mode
- ✅ **Auto-routing** by J.A.R.V.I.S. (or manually pick an agent)
- ✅ Works on Windows (also Mac/Linux)

---

## Quick Start (Easiest)

### Step 1: Install
- Install **Python 3.10+**
- Install **Ollama**: https://ollama.com/

### Step 2: Download a local model
```bash
ollama pull qwen3.5:4b
```

### Step 3: Run

#### Windows (easiest)
- Double-click **`run_status.bat`** (checks setup)
- Double-click **`run_web.bat`** (opens local web app)
- Open: **http://127.0.0.1:8000**

#### Terminal (all platforms)
```bash
python main.py --status
python web_app.py
```
Then open `http://127.0.0.1:8000`

---

## Web UI (Recommended for most users)

Start:
```bash
python web_app.py
```

Features:
- Chat in browser
- J.A.R.V.I.S. auto-selects the best sub-agent
- Manually select any agent
- Shows local Ollama status/model

---

## Terminal Chat Mode

```bash
python main.py --chat
```

Commands inside chat:
- `/list` = show all agents
- `/agent homer` = force a specific agent
- `/auto` = go back to auto-routing
- `/exit` = quit

---

## One-shot Prompt (CLI)

```bash
python main.py --ask "Create a secure login plan for a web app"
```

Force a specific agent:
```bash
python main.py --agent homer --ask "Write Python code to parse a CSV file"
python main.py --agent karen-security --ask "Review password reset security risks"
python main.py --agent friday --ask "Make a 7-day study plan for Python"
```

---

## Example Prompts (Copy/Paste)

- `Plan a 7-day roadmap to learn Python` (F.R.I.D.A.Y.)
- `Compare FastAPI vs Flask for a small project` (E.D.I.T.H.)
- `Write a Python script to rename files in a folder` (H.O.M.E.R.)
- `Review this code for bugs and risks` (U.L.T.R.O.N. Review)
- `Create test cases for a login page` (H.E.R.B.I.E. QA)
- `Analyze this CSV sales data and give insights` (V.I.S.I.O.N. Analytics)
- `How can I secure a login system?` (K.A.R.E.N. Security)
- `Write a polite support reply for a refund request` (M.A.I.N.F.R.A.M.E. Support)
- `Create a Docker deployment plan for a Python app` (D.U.M.-E. Protocol)

More: see `examples/demo_prompts.md`

---

## Agents (Main + 10 Sub-Agents)

| Key | Agent | Role |
|---|---|---|
| `jarvis` | **J.A.R.V.I.S. (Main AI)** | Orchestrates and routes tasks |
| `friday` | F.R.I.D.A.Y. | Planning & coordination |
| `edith` | E.D.I.T.H. | Research & comparison |
| `homer` | H.O.M.E.R. | Coding & implementation |
| `ultron-review` | U.L.T.R.O.N. Review | Code/risk review |
| `herbie-qa` | H.E.R.B.I.E. QA | Testing & QA |
| `vision-analytics` | V.I.S.I.O.N. Analytics | Data analysis & insights |
| `karen-security` | K.A.R.E.N. Security | Security & privacy |
| `mainframe-support` | M.A.I.N.F.R.A.M.E. Support | Support & communication |
| `dume-ops` | D.U.M.-E. Protocol | DevOps & operations |

---

## Project Structure

```text
.
├── main.py                      # CLI (main entry)
├── web_app.py                   # Local Web UI (easy mode)
├── run_chat.bat / run_chat.sh   # Start terminal chat
├── run_web.bat / run_web.sh     # Start web UI
├── run_status.bat               # Check local setup
├── marvel_ai/
│   ├── agents.py                # Agent registry (main + 10 sub-agents)
│   ├── llm.py                   # Local Ollama client
│   └── orchestrator.py          # J.A.R.V.I.S. routing
├── agents/                      # Detailed agent specs + system prompts
├── examples/                    # Prompt examples
├── .env.example                 # Local config template (no secrets)
├── requirements.txt
└── README.md
```

---

## Configuration (Optional)

You can set environment variables (or copy `.env.example`):

- `MARVEL_AI_PROVIDER=ollama` (default)
- `MARVEL_AI_MODEL=qwen3.5:4b` (default)
- `OLLAMA_HOST=http://localhost:11434` (default)
- `MARVEL_AI_TIMEOUT=300`

CLI override example:
```bash
python main.py --model qwen3:4b --ask "Hello from JARVIS"
```

---

## Troubleshooting

### "Could not connect to Ollama"
- Make sure Ollama is installed and running
- Try: `ollama list`
- Start Ollama app/service, then run `python main.py --status`

### "Model not found"
- Pull the model:
  ```bash
  ollama pull qwen3.5:4b
  ```

### Slow first response / timeout
- First run can be slow while the model loads
- Try a smaller/faster model:
  ```bash
  python main.py --model qwen3:4b --chat
  ```

### Python not found
- Install Python 3.10+ and reopen terminal
- On Windows, make sure Python is added to PATH

---

## Safety / Privacy

- No API keys stored in this repo
- No personal data required
- Runs with local Ollama by default
- `.env` files are ignored by git

---

## Contributing

Contributions are welcome:
- improve agent prompts
- add UI features
- add new local model providers
- improve routing quality

Open an issue or pull request.

## License

MIT License (see `LICENSE`).