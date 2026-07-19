# Experiment: does a slimmer Codex base help Sol?

## Question

Does Codex's default instruction harness materially reduce GPT-5.6 Sol's coding efficiency compared with a narrowly scoped base prompt?

## Design

The experiment was run on 2026-07-19 with Codex CLI 0.144.5 on macOS arm64.

The workload was Tura Benchmark's `agourlay__zip-password-finder.source-port-python` task from [`Tura-AI/benchmark`](https://github.com/Tura-AI/benchmark) at commit `7e76255acf857ace62b84fd85cbf0d4c1ffc4d04`.

One control and one treatment completed:

- **A1, control:** stock Codex built-in base instructions.
- **B1, treatment:** the exact 156-word [`measured-slim-base.md`](../prompts/measured-slim-base.md) supplied through `model_instructions_file`.
- **B2:** interrupted at the operator's request and excluded.
- **A2:** not run. Further paid replication was stopped.

Both completed arms used GPT-5.6 Sol, `model_reasoning_effort = "high"`, the default service tier, the same task prompt, and the same non-base instructions. Both used Codex's `--dangerously-bypass-approvals-and-sandbox` flag. That boundary was held constant; it was not the treatment.

The captured base payload sizes were:

| Prompt | Words | Bytes | Role |
|---|---:|---:|---|
| Stock Codex base | 2,826 | 17,767 | A1 control |
| Measured slim base | 156 | 1,095 | B1 treatment |
| Hardened slim base | 128 | 903 | reviewed successor, not measured |
| Lean global AGENTS | 99 | 691 | recommended durable guidance, not measured |

The stock base text is not redistributed. Only its observed size is recorded.

## Results

| Metric | A1 stock | B1 slim | Reduction |
|---|---:|---:|---:|
| Elapsed milliseconds | 1,424,239 | 897,851 | 36.96% |
| First-output milliseconds | 5,205 | 1,633 | 68.63% |
| Input tokens | 2,234,595 | 1,635,670 | 26.80% |
| Cached input tokens | 2,071,296 | 1,528,064 | 26.23% |
| Output tokens | 34,322 | 23,602 | 31.23% |
| Reasoning tokens | 11,769 | 6,677 | 43.27% |
| Total tokens | 2,268,917 | 1,659,272 | 26.87% |
| LLM rounds | 34 | 28 | 17.65% |
| Peak context tokens | 86,375 | 79,327 | 8.16% |
| Benchmark API-equivalent estimate | $2.881803 | $2.010122 | 30.25% |

The cost row is the benchmark's estimate using published API token prices, not an invoice or a claim about ChatGPT credit accounting.

## Correctness and the evaluator rerun

B1's automatic evaluator completed with 18 passed and 0 failed checks.

A1's model run itself completed, but the harness attempted to launch `python`, which was absent on the test Mac, and recorded `spawnSync python ENOENT`. The same deterministic evaluator was rerun with `python3` against the unchanged A1 workspace on 2026-07-19 and again during publication. Both reruns produced 18 passed and 0 failed checks, covering all 11 discovered command behaviors.

Therefore the completed pair has observed score parity. The original A1 summary remains stale about the harness failure; this repository states the rerun explicitly instead of rewriting the source artifact.

## What the result supports

- A much smaller base prompt can preserve correctness on at least this coding workload.
- The completed slim run used less elapsed time, fewer rounds, and fewer input/output/reasoning tokens.
- The default harness can plausibly impose material overhead for focused coding work.
- The improvement is large enough to justify a broader, pre-registered replication if someone wants a causal estimate.

## What the result does not support

- It does not prove the effect is caused only by prompt length.
- It does not establish an average improvement across repositories or task types.
- It does not test Codex Desktop, IDE, browser, document, security-audit, or other specialized workflows.
- It does not test the 128-word hardened successor.
- It does not compare reasoning-effort levels, Plan effort, verbosity, compaction thresholds, service tiers, plugins, or MCP configurations.
- It does not justify removing safety/tool instructions globally.

The input was heavily cached in both arms, so elapsed time, rounds, output tokens, and reasoning tokens are more informative than simply comparing nominal input volume.

## Four-cycle tactical review

After the paid pair, eight read-only reviews were integrated in exactly four cycles:

| Cycle | Tactics | Decision |
|---|---|---|
| 1 | Prompt economy; capability/safety | Replace the original treatment with a hardened candidate for future use; reject an ultra-minimal prompt. |
| 2 | Startup-context audit; effectiveness preservation | Shorten global AGENTS and remove duplicate developer guidance; do not broadly uninstall progressively loaded skills. |
| 3 | Runtime tuning; Desktop/CLI deployment | Use Sol/high, Plan/high, low verbosity; reject a global base replacement. |
| 4 | Adversarial red team; practical operator review | Prefer an explicit CLI profile, use trusted-project activation second, and unset unvalidated compaction/tier overrides. |

The final ranking was:

1. Stock base globally + lean global AGENTS + no duplicate developer instructions + explicit CLI slim profile.
2. Project-scoped slim override for trusted repositories needing Desktop activation.
3. Stock base only.
4. Global slim replacement—rejected because of its cross-task capability blast radius.

## Sources and configuration semantics

- OpenAI's [`model_instructions_file` configuration reference](https://learn.chatgpt.com/docs/config-file/config-reference) describes it as an override of the built-in base instructions.
- [Profiles and project configuration](https://learn.chatgpt.com/docs/config-file/config-advanced#profiles) document separate CLI profile files, trusted project layers, and relative path resolution.
- [AGENTS.md guidance](https://learn.chatgpt.com/docs/agent-configuration/agents-md) recommends short, practical layered instructions.
- [Fast mode](https://learn.chatgpt.com/docs/agent-configuration/speed) is roughly 1.5x faster for GPT-5.6 at 2.5x ChatGPT credit consumption, so it was not selected as a cost-balanced default.

These links and configuration recommendations reflect the documentation available on 2026-07-19.
