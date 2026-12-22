# MARVEL AI Initiative: Local Main AI + 10 Sub-Agents

A professional, local-first Marvel-comics-inspired AI agent project.

- **Main AI:** `J.A.R.V.I.S.` (orchestrator)
- **10 sub-agents:** `F.R.I.D.A.Y.`, `E.D.I.T.H.`, `H.O.M.E.R.`, `U.L.T.R.O.N. Review`, `H.E.R.B.I.E. QA`, `V.I.S.I.O.N. Analytics`, `K.A.R.E.N. Security`, `M.A.I.N.F.R.A.M.E. Support`, `D.U.M.-E. Protocol`
- **Runs locally** using **Ollama** (no API keys required)

> Fan-made project inspired by Marvel comics AI/robot/system names. Not affiliated with or endorsed by Marvel.

## How it works

1. You send a task to `main.py`.
2. **J.A.R.V.I.S. (main AI)** selects the best sub-agent (or handles it directly).
3. The selected agent's system prompt (from `agents/*.md`) is loaded.
4. The local Ollama model generates the response.

## Project structure

```text
.
├── main.py                      # Local CLI (main entry)
├── marvel_ai/
│   ├── __init__.py
│   ├── agents.py                # Agent registry (main + 10 sub-agents)
│   ├── llm.py                   # Local Ollama client
│   └── orchestrator.py          # J.A.R.V.I.S. routing/orchestration
├── agents/                      # Detailed agent specs + system prompts
├── examples/
├── .env.example
├── requirements.txt
└── README.md
```

## Requirements

- Python 3.10+ (tested with Python 3.12)
- [Ollama](https://ollama.com/) installed and running locally
- At least one local model pulled in Ollama

Example:

```bash
ollama pull qwen3.5:4b
```

## Run locally

### Quick start (Windows)
1. Install Python 3.10+ and Ollama.
2. Pull a local model:
   ```bash
   ollama pull qwen3.5:4b
   ```
3. Double-click `run_status.bat` to check setup.
4. Double-click `run_chat.bat` to start chatting.

### Command line

#### 1) Check setup
```bash
python main.py --status
```

#### 2) List main AI + sub-agents
```bash
python main.py --list
```

#### 3) Ask a task (auto-routed by J.A.R.V.I.S.)
```bash
python main.py --ask "Create a plan for building a login system"
```

#### 4) Force a specific sub-agent
```bash
python main.py --agent homer --ask "Write a Python function to validate an email address"
python main.py --agent karen-security --ask "Review password reset security risks"
```

#### 5) Interactive chat mode
```bash
python main.py --chat
```

Mac/Linux:
```bash
./run_chat.sh
```

Chat commands:
- `/list` - show agents
- `/agent <key>` - force a sub-agent (example: `/agent homer`)
- `/auto` - return to automatic routing by J.A.R.V.I.S.
- `/exit` - quit

## Configuration (optional)

You can set environment variables (or copy `.env.example`):

- `MARVEL_AI_PROVIDER=ollama` (default)
- `MARVEL_AI_MODEL=qwen3.5:4b` (default)
- `OLLAMA_HOST=http://localhost:11434` (default)
- `MARVEL_AI_TIMEOUT=300`

You can also pass CLI overrides:

```bash
python main.py --model qwen3.5:4b --ask "Summarize this project"
```

## Agent keys

- `jarvis` (main AI)
- `friday`
- `edith`
- `homer`
- `ultron-review`
- `herbie-qa`
- `vision-analytics`
- `karen-security`
- `mainframe-support`
- `dume-ops`

## Notes

- No API keys are stored in this project.
- The `.gitignore` excludes `.env` files.
- If Ollama is not running or the model is missing, the CLI will show a clear local setup error.