# Week 2 Lab - Prompt Engineering and OpenAI API Basics

## Goal
Resolve the Week 2 lab requirements:
- Build a prompt that extracts factual claims from a paragraph.
- Call the OpenAI API to summarize and reformat text.

## Implementation
- CLI script: src/week2_lab.py
- Input paragraph: data/week2_article.txt
- Output directory (default): out/week2

## Prompt 1 - Claim Extraction
The script uses `build_claim_extraction_prompt(...)` and enforces structured JSON with a strict schema.

Expected `claims.json` format (canonical input-ready format):
```json
[
  {
    "id": "C-001",
    "text": "AI assistants can summarize product requirements.",
    "entities": {
      "domain": "software teams"
    }
  }
]
```

## Prompt 2 - Summary + Reformat
The script uses `build_summary_prompt(...)` and a strict JSON schema for:
- `bullets`: exactly 3 strings
- `takeaway`: single concise sentence
- `reformatted_text`: paragraph-style rewrite

Expected `summary.json` format:
```json
{
  "bullets": ["...", "...", "..."],
  "takeaway": "...",
  "reformatted_text": "..."
}
```

The script also writes `summary.md` for human-readable review.

## Run
```bash
source .venv/bin/activate
python -m src.week2_lab --input data/week2_article.txt --outdir out/week2 --model gpt-4.1-mini
```

## Notes on Level-1 Spec Alignment
- Structured outputs: satisfied via strict JSON schema and deterministic keys.
- Reproducible artifacts: outputs are written to versionable files under `out/week2`.
- Simplicity and local run: one CLI command, one input file, and explicit output files.
- Prompt engineering: extraction and summarization prompts are separated and reusable.

## Optional Variation
To run this lab on a different paragraph:
```bash
python -m src.week2_lab --input path/to/paragraph.txt --outdir out/week2_custom
```
