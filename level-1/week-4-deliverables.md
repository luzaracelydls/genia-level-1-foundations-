# Week 4 Deliverables - Intro to Agents (Single-Agent)

## Delivered Artifacts
- Prototype runtime:
  - src/week4_run.py
  - src/week4_agent.py
  - src/tools/search_tool.py
- Deterministic data generation:
  - src/generate_data.py
- Design documentation:
  - level-1/week-4-design-doc.md

## Commands
```bash
source .venv/bin/activate
python -m src.generate_data --seed 42
python -m src.week4_run --claims data/claims.json --evidence data/evidence.json --results out/week4/results.json --report out/week4/audit_report.md
```

## Expected Output Files
- data/claims.json
- data/claims.txt
- data/evidence.json
- out/week4/results.json
- out/week4/audit_report.md

## Alignment to Syllabus Week 4 Labs
- Single-agent loop with confidence classification:
  - Implemented in SingleAgentVerifier.
- Tool-call step for web-style lookup simulation:
  - Implemented via SearchTool evidence retrieval abstraction.

## Alignment to Level-1 SPEC
- FR-1/FR-2 ingestion and normalization through structured claim models.
- FR-3 deterministic data generation with seed parameter.
- FR-5 tool-based retrieval via SearchTool abstraction.
- FR-6/FR-7/FR-8 classification outputs in JSON + Markdown report.
- FR-9 explicit failure handling for insufficient evidence, ambiguity, and timeout.
