"""Shared helpers for the Constrained_Indic_Codemixing generation scripts.

Credentials are read from environment variables. Never hard-code keys:
    SARVAM_API_KEY   Sarvam AI subscription key
    HF_TOKEN         Hugging Face write token (only for pushing)
"""
import json
import os
from pathlib import Path

import requests

LANGS = {
    "hi": "Hindi",
    "bn": "Bengali",
    "mr": "Marathi",
    "ta": "Tamil",
    "te": "Telugu",
    "kn": "Kannada",
}
SARVAM_LANG_CODES = {k: f"{k}-IN" for k in LANGS}

PROMPT_DIR = Path(__file__).resolve().parent.parent / "prompts"
SARVAM_CHAT_URL = "https://api.sarvam.ai/v1/chat/completions"


def load_prompt(kind: str, lang: str) -> str:
    """kind is 'naturalistic' (grammatically constrained) or 'unnaturalistic' (violations)."""
    name = LANGS[lang].lower()
    text = (PROMPT_DIR / f"prompt_for_{kind}_{name}_english.txt").read_text(encoding="utf-8")
    text = text.strip()
    # The prompt files were saved as Python triple-quoted strings.
    if text.startswith('"""') and text.endswith('"""'):
        text = text[3:-3]
    return text


def fill_prompt(template: str, lang: str, native: str, transliterated: str) -> str:
    # str.replace instead of str.format, because the templates contain JSON braces.
    return (template.replace("{TARGET_LANG_NAME}", LANGS[lang])
                    .replace("{pure_text}", str(native))
                    .replace("{transliterated_text}", str(transliterated)))


def call_sarvam_chat(prompt_text: str, max_tokens: int, model: str = "sarvam-105b-conversations",
                     temperature: float = 0.2):
    """Streamed chat completion with JSON output, as used to build the dataset.
    Returns the parsed JSON object, or None if the call or the parse failed."""
    headers = {
        "api-subscription-key": os.environ["SARVAM_API_KEY"],
        "Content-Type": "application/json",
    }
    payload = {
        "model": model,
        "messages": [{"role": "user", "content": prompt_text}],
        "temperature": temperature,
        "top_p": 1,
        "max_tokens": max_tokens,
        "stream": True,
        "response_format": {"type": "json_object"},
    }
    full = ""
    try:
        resp = requests.post(SARVAM_CHAT_URL, headers=headers, json=payload, stream=True, timeout=300)
        if resp.status_code != 200:
            print(f"HTTP {resp.status_code}: {resp.text[:300]}")
            return None
        for line in resp.iter_lines():
            if not line:
                continue
            line = line.decode("utf-8")
            if not line.startswith("data: "):
                continue
            data = line[6:]
            if data == "[DONE]":
                break
            chunk = json.loads(data)
            choices = chunk.get("choices") or []
            if choices:
                delta = choices[0].get("delta", {})
                if delta.get("content"):
                    full += delta["content"]
        return json.loads(full)
    except Exception as e:  # network errors and invalid JSON are both treated as a failed row
        print(f"Call failed: {e}")
        return None


def read_jsonl(path):
    with open(path, encoding="utf-8") as f:
        return [json.loads(line) for line in f if line.strip()]


def write_jsonl(rows, path):
    with open(path, "w", encoding="utf-8") as f:
        for r in rows:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
