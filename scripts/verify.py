#!/usr/bin/env python3
"""Verify the sanitized A/B record and public configuration artifacts."""

from __future__ import annotations

import json
import tomllib
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
EVIDENCE = ROOT / "evidence" / "ab-results.json"


def reduction(control: float, treatment: float) -> float:
    return round((control - treatment) / control * 100, 2)


def word_and_byte_count(path: Path) -> tuple[int, int]:
    raw = path.read_bytes()
    return len(raw.decode("utf-8").split()), len(raw)


def main() -> None:
    data = json.loads(EVIDENCE.read_text(encoding="utf-8"))
    control = data["control"]
    treatment = data["treatment"]

    metric_keys = (
        "elapsed_ms",
        "first_output_ms",
        "input_tokens",
        "cached_input_tokens",
        "output_tokens",
        "reasoning_tokens",
        "total_tokens",
        "llm_rounds",
        "peak_context_tokens",
        "api_equivalent_cost_estimate_usd",
    )
    for key in metric_keys:
        actual = reduction(control[key], treatment[key])
        expected = data["reductions_percent"][key]
        assert actual == expected, f"{key}: expected {expected}, calculated {actual}"

    assert control["python3_rerun"] == {
        "passed": 18,
        "failed": 0,
        "rerun_again_during_publication": True,
    }
    assert treatment["automatic_evaluator"] == {"passed": 18, "failed": 0}

    prompt_expectations = {
        ROOT / treatment["base_instructions"]: (
            treatment["base_prompt_words"],
            treatment["base_prompt_bytes"],
        ),
        ROOT / data["reviewed_successor"]["path"]: (
            data["reviewed_successor"]["words"],
            data["reviewed_successor"]["bytes"],
        ),
        ROOT / data["lean_global_agents"]["path"]: (
            data["lean_global_agents"]["words"],
            data["lean_global_agents"]["bytes"],
        ),
    }
    for path, expected in prompt_expectations.items():
        actual = word_and_byte_count(path)
        assert actual == expected, f"{path.relative_to(ROOT)}: expected {expected}, got {actual}"

    config = tomllib.loads((ROOT / "examples" / "recommended-config.toml").read_text())
    assert config == {
        "model": "gpt-5.6-sol",
        "model_reasoning_effort": "high",
        "plan_mode_reasoning_effort": "high",
        "model_verbosity": "low",
        "approval_policy": "never",
        "sandbox_mode": "danger-full-access",
    }
    forbidden_global_keys = {
        "developer_instructions",
        "model_instructions_file",
        "model_auto_compact_token_limit",
        "model_auto_compact_token_limit_scope",
        "service_tier",
    }
    assert forbidden_global_keys.isdisjoint(config)

    slim = tomllib.loads((ROOT / "examples" / "slim.config.toml").read_text())
    assert set(slim) == {"model_instructions_file"}
    assert slim["model_instructions_file"].endswith("/prompts/hardened-slim-base.md")

    print("OK: evidence arithmetic, score parity, prompt sizes, and TOML artifacts verified")


if __name__ == "__main__":
    main()
