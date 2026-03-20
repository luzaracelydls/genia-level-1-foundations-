# Week 4 Design Doc - Single-Agent Claim Verifier

## Objective
Deliver a simple, reproducible single-agent workflow that classifies claims as verified, false, or unverified with confidence, citations, and transparent failure modes.

## Inputs
- claims.json: batch of claims with id, text, entities, expected_label.
- evidence.json: source snippets indexed by claim_id and metadata.
- runtime config: timeout, retries, output paths.

## Outputs
- results.json: structured per-claim classification output.
- audit_report.md: human-readable summary with rationale and citations.

## Agent Workflow (Linear)
1. Ingest claims from claims.json.
2. For each claim, call the lookup tool (simulated web-style retrieval).
3. Evaluate evidence stances (support, contradict, neutral).
4. Classify claim and assign confidence.
5. Capture failure modes when evidence is missing/ambiguous or tool times out.
6. Write JSON and Markdown artifacts.

## Components
- src/generate_data.py
  - Deterministic dataset generator using a seed.
  - Produces claims.json, claims.txt, and evidence.json.
- src/tools/search_tool.py
  - SearchTool abstraction with timeout/retry behavior.
  - Local evidence lookup simulating web-style retrieval.
- src/week4_agent.py
  - SingleAgentVerifier loop and classification policy.
- src/week4_run.py
  - CLI runner to execute the full week-4 prototype.

## Classification Policy
- verified:
  - Evidence includes support snippets and no contradictions.
- false:
  - Evidence includes contradict snippets and no support.
- unverified:
  - No evidence, mixed evidence, or tool timeout.

Confidence is deterministic and derived from evidence stance counts, capped at 0.95.

## Failure Modes
- insufficient_evidence: no useful snippets returned.
- ambiguous_claim: both support and contradict evidence found.
- tool_timeout: retrieval exceeded timeout despite retries.

## Determinism and Reproducibility
- Dataset generation uses a configurable seed.
- Retrieval is local and deterministic.
- Classification logic is rule-based and deterministic.
- Running with the same input files and config produces identical outputs.

## Runbook
```bash
source .venv/bin/activate
python -m src.generate_data --seed 42 --claims data/claims.json --claims-txt data/claims.txt --evidence data/evidence.json
python -m src.week4_run --claims data/claims.json --evidence data/evidence.json --results out/week4/results.json --report out/week4/audit_report.md
```

## Week 4 Deliverables Mapping
- Working prototype with tool-call stub:
  - Provided by src/week4_agent.py + src/week4_run.py + SearchTool.
- Short design doc with inputs/outputs/steps:
  - This document.
