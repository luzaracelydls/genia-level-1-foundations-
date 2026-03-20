# Week 3 Mini-Project Scaffold (Copilot-Assisted)

## Goal
Scaffold a small CLI that reads and writes files, with deterministic behavior and simple observability.

## Implemented Components
- CLI entrypoint: src/week3_cli.py
- Input sample: data/week3_input.txt
- Example outputs: out/week3/*.txt or out/week3/*.json

## CLI Features
- Reads text from an input file.
- Applies one transformation operation.
- Writes transformed output to a file.
- Optionally writes run metadata to JSON.

## Supported Operations
- normalize: trim whitespace and collapse repeated blank lines.
- number-lines: prefix each line with a stable line number.
- json-claims: convert non-empty lines into claim-like JSON objects.

## Example Commands
```bash
source .venv/bin/activate
python -m src.week3_cli --input data/week3_input.txt --output out/week3/normalized.txt --operation normalize --meta out/week3/meta_normalize.json
python -m src.week3_cli --input data/week3_input.txt --output out/week3/numbered.txt --operation number-lines --meta out/week3/meta_numbered.json
python -m src.week3_cli --input data/week3_input.txt --output out/week3/claims.json --operation json-claims --meta out/week3/meta_claims.json
```

## Why This Matches Level-1 SPEC Principles
- Simplicity: single-file CLI with explicit inputs and outputs.
- Reproducibility: deterministic transformations for the same input.
- Structured outputs: `json-claims` emits parseable JSON for downstream steps.
- Observability: metadata JSON captures run details.

## Scaffold Notes
This scaffold is intentionally small so it can be extended in Week 4 into a fuller single-agent pipeline with tool calls and confidence scoring.
