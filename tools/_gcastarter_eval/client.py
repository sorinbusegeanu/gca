from __future__ import annotations

import json
import os
import time
import urllib.error
import urllib.request
from typing import Any


def completion_url(endpoint: str) -> str:
    endpoint = endpoint.rstrip("/")
    if endpoint.endswith("/chat/completions"):
        return endpoint
    if endpoint.endswith("/v1"):
        return endpoint + "/chat/completions"
    return endpoint + "/v1/chat/completions"


def request_completion(
    *, endpoint: str, model: str, messages: list[dict[str, Any]], schema: dict[str, Any],
    temperature: float, max_tokens: int, reasoning: str, timeout_s: float,
    response_format: str = "json_schema",
    api_key: str | None = None,
) -> tuple[dict[str, Any], float]:
    payload = {
        "model": model,
        "messages": messages,
        "temperature": temperature,
        "max_tokens": max_tokens,
        "chat_template_kwargs": {"enable_thinking": reasoning.casefold() in {"on", "true", "enabled"}},
        "response_format": ({
            "type": "json_schema",
            "json_schema": {"name": "gcastarter_offline_action", "strict": True, "schema": schema},
        } if response_format == "json_schema" else {"type": "json_object"}),
    }
    headers = {"Content-Type": "application/json"}
    key = api_key or os.getenv("OPENAI_API_KEY")
    if key:
        headers["Authorization"] = f"Bearer {key}"
    request = urllib.request.Request(
        completion_url(endpoint), data=json.dumps(payload).encode("utf-8"), headers=headers, method="POST"
    )
    started = time.perf_counter()
    try:
        with urllib.request.urlopen(request, timeout=timeout_s) as response:
            raw = response.read()
        elapsed = time.perf_counter() - started
        return json.loads(raw), elapsed
    except urllib.error.HTTPError as exc:
        body = exc.read().decode("utf-8", errors="replace")
        raise RuntimeError(f"HTTP {exc.code}: {body[:1500]}") from exc
    except urllib.error.URLError as exc:
        raise RuntimeError(f"endpoint request failed: {exc.reason}") from exc


def response_text(response: dict[str, Any]) -> str:
    choices = response.get("choices") or []
    if not choices:
        raise ValueError("completion response has no choices")
    message = choices[0].get("message") or {}
    content = message.get("content")
    if isinstance(content, str):
        return content
    if isinstance(content, list):
        return "".join(str(item.get("text", "")) for item in content if isinstance(item, dict))
    raise ValueError("completion response has no textual message content")

