from __future__ import annotations

import argparse
import json
from pathlib import Path

from openai import OpenAI
from pydantic import BaseModel, Field

from src.prompts import build_claim_extraction_prompt, build_summary_prompt


class ExtractedClaim(BaseModel):
    id: str
    text: str
    entities: dict = Field(default_factory=dict)


class ClaimsOutput(BaseModel):
    claims: list[ExtractedClaim] = Field(default_factory=list)


class SummaryOutput(BaseModel):
    bullets: list[str] = Field(default_factory=list)
    takeaway: str
    reformatted_text: str


EXTRACTION_JSON_SCHEMA = {
    "name": "claims_output",
    "schema": {
        "type": "object",
        "properties": {
            "claims": {
                "type": "array",
                "items": {
                    "type": "object",
                    "properties": {
                        "id": {"type": "string"},
                        "text": {"type": "string"},
                        "entities": {"type": "object"},
                    },
                    "required": ["id", "text", "entities"],
                    "additionalProperties": False,
                },
            }
        },
        "required": ["claims"],
        "additionalProperties": False,
    },
}


SUMMARY_JSON_SCHEMA = {
    "name": "summary_output",
    "schema": {
        "type": "object",
        "properties": {
            "bullets": {
                "type": "array",
                "items": {"type": "string"},
                "minItems": 3,
                "maxItems": 3,
            },
            "takeaway": {"type": "string"},
            "reformatted_text": {"type": "string"},
        },
        "required": ["bullets", "takeaway", "reformatted_text"],
        "additionalProperties": False,
    },
}


def extract_claims(client: OpenAI, model: str, paragraph: str) -> ClaimsOutput:
    prompt = build_claim_extraction_prompt(paragraph)
    completion = client.responses.create(
        model=model,
        input=[
            {
                "role": "user",
                "content": [{"type": "input_text", "text": prompt}],
            }
        ],
        text={
            "format": {
                "type": "json_schema",
                "name": EXTRACTION_JSON_SCHEMA["name"],
                "schema": EXTRACTION_JSON_SCHEMA["schema"],
                "strict": True,
            }
        },
        temperature=0,
    )
    parsed = json.loads(completion.output_text)
    return ClaimsOutput.model_validate(parsed)


def summarize_and_reformat(client: OpenAI, model: str, paragraph: str) -> SummaryOutput:
    task_prompt = (
        build_summary_prompt(paragraph)
        + "\nReturn strict JSON with keys: bullets (exactly 3), takeaway, reformatted_text."
    )
    completion = client.responses.create(
        model=model,
        input=[
            {
                "role": "user",
                "content": [{"type": "input_text", "text": task_prompt}],
            }
        ],
        text={
            "format": {
                "type": "json_schema",
                "name": SUMMARY_JSON_SCHEMA["name"],
                "schema": SUMMARY_JSON_SCHEMA["schema"],
                "strict": True,
            }
        },
        temperature=0.2,
    )
    parsed = json.loads(completion.output_text)
    return SummaryOutput.model_validate(parsed)


def write_summary_markdown(summary: SummaryOutput) -> str:
    lines = ["# Week 2 Summary Output", "", "## Bullets"]
    for bullet in summary.bullets:
        lines.append(f"- {bullet}")
    lines += ["", "## Takeaway", summary.takeaway, "", "## Reformatted Text", summary.reformatted_text, ""]
    return "\n".join(lines)


def main() -> None:
    parser = argparse.ArgumentParser(description="Week 2 lab: extraction + summary with OpenAI API")
    parser.add_argument("--input", default="data/week2_article.txt", help="Path to source paragraph")
    parser.add_argument("--outdir", default="out/week2", help="Output directory for Week 2 artifacts")
    parser.add_argument("--model", default="gpt-4.1-mini", help="OpenAI model name")
    args = parser.parse_args()

    input_text = Path(args.input).read_text(encoding="utf-8").strip()
    outdir = Path(args.outdir)
    outdir.mkdir(parents=True, exist_ok=True)

    client = OpenAI()

    claims = extract_claims(client, args.model, input_text)
    summary = summarize_and_reformat(client, args.model, input_text)

    claims_path = outdir / "claims.json"
    summary_json_path = outdir / "summary.json"
    summary_md_path = outdir / "summary.md"

    claims_path.write_text(
        json.dumps([item.model_dump() for item in claims.claims], indent=2),
        encoding="utf-8",
    )
    summary_json_path.write_text(json.dumps(summary.model_dump(), indent=2), encoding="utf-8")
    summary_md_path.write_text(write_summary_markdown(summary), encoding="utf-8")

    print(f"Wrote: {claims_path}")
    print(f"Wrote: {summary_json_path}")
    print(f"Wrote: {summary_md_path}")


if __name__ == "__main__":
    main()
