from __future__ import annotations

import json
import os
import socket
import urllib.error
import urllib.request
from dataclasses import dataclass


class LLMError(RuntimeError):
    pass


@dataclass
class LLMConfig:
    provider: str = "ollama"
    model: str = "qwen3.5:4b"
    host: str = "http://localhost:11434"
    timeout: int = 300

    @classmethod
    def from_env(cls) -> "LLMConfig":
        return cls(
            provider=os.getenv("MARVEL_AI_PROVIDER", "ollama").strip().lower(),
            model=os.getenv("MARVEL_AI_MODEL", "qwen3.5:4b").strip(),
            host=os.getenv("OLLAMA_HOST", "http://localhost:11434").strip().rstrip("/"),
            timeout=int(os.getenv("MARVEL_AI_TIMEOUT", "180")),
        )


class OllamaClient:
    def __init__(self, config: LLMConfig):
        self.config = config

    def chat(self, messages: list[dict[str, str]], temperature: float = 0.3) -> str:
        payload = {
            "model": self.config.model,
            "messages": messages,
            "stream": False,
            "options": {"temperature": temperature},
        }
        url = f"{self.config.host}/api/chat"
        data = json.dumps(payload).encode("utf-8")
        req = urllib.request.Request(
            url,
            data=data,
            headers={"Content-Type": "application/json"},
            method="POST",
        )
        try:
            with urllib.request.urlopen(req, timeout=self.config.timeout) as resp:
                body = json.loads(resp.read().decode("utf-8"))
        except urllib.error.HTTPError as e:
            detail = e.read().decode("utf-8", errors="ignore")
            raise LLMError(
                f"Ollama request failed ({e.code}). Is the model '{self.config.model}' installed? "
                f"Details: {detail[:300]}"
            ) from e
        except (TimeoutError, socket.timeout) as e:
            raise LLMError(
                f"Ollama request timed out after {self.config.timeout}s while using model '{self.config.model}'. "
                "The model may still be loading. Try again, use a smaller model (e.g. qwen3:4b), "
                "or increase MARVEL_AI_TIMEOUT."
            ) from e
        except urllib.error.URLError as e:
            # Some urllib/socket timeout cases surface as URLError.
            if isinstance(getattr(e, "reason", None), (TimeoutError, socket.timeout)):
                raise LLMError(
                    f"Ollama request timed out after {self.config.timeout}s while using model '{self.config.model}'. "
                    "Try again, use a smaller model (e.g. qwen3:4b), or increase MARVEL_AI_TIMEOUT."
                ) from e
            raise LLMError(
                "Could not connect to Ollama at "
                f"{self.config.host}. Start Ollama and make sure a local model is installed. "
                f"Example: ollama pull qwen3.5:4b"
            ) from e

        message = body.get("message", {})
        content = message.get("content", "")
        if not content:
            # Some models may return thinking/other shapes; fall back safely.
            content = body.get("response", "") or str(body)[:500]
        return content.strip()

    def check(self) -> tuple[bool, str]:
        try:
            req = urllib.request.Request(f"{self.config.host}/api/tags", method="GET")
            with urllib.request.urlopen(req, timeout=10) as resp:
                body = json.loads(resp.read().decode("utf-8"))
            models = [m.get("name", "") for m in body.get("models", [])]
            if not models:
                return False, "Ollama is running but no models are installed."
            if self.config.model in models or any(m.startswith(self.config.model + ":") or self.config.model.startswith(m.split(":")[0]) for m in models):
                return True, f"Ollama ready. Models: {', '.join(models[:5])}"
            return True, f"Ollama running. Requested model '{self.config.model}' not found; installed: {', '.join(models[:5])}"
        except Exception as e:
            return False, f"Ollama not reachable at {self.config.host}: {e}"


def create_client(config: LLMConfig | None = None) -> OllamaClient:
    cfg = config or LLMConfig.from_env()
    if cfg.provider != "ollama":
        raise LLMError(
            f"Unsupported provider '{cfg.provider}'. This local project currently supports provider=ollama."
        )
    return OllamaClient(cfg)
