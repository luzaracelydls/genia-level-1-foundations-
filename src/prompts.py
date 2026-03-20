from __future__ import annotations


def build_claim_extraction_prompt(paragraph: str) -> str:
    return f"""Extract atomic factual claims from the paragraph.
Return strict JSON with the schema:
{{
  "claims": [
    {{"id": "C-001", "text": "...", "entities": {{"company": "..."}}}}
  ]
}}

Paragraph:
{paragraph}
"""


def build_summary_prompt(text: str) -> str:
    return f"""Summarize the following text in 3 bullets and a one-sentence takeaway.

Text:
{text}
"""


def build_verification_prompt(claim: str, evidence: str) -> str:
    return f"""You are a single-agent fact-checking auditor.
Use only provided evidence. Do not use prior knowledge.

Claim:
{claim}

Evidence:
{evidence}

Return strict JSON:
{{
  "classification": "verified|false|unverified",
  "confidence": 0.0,
  "citations": ["title (publisher, date)"],
  "rationale": "One concise paragraph.",
  "failure_mode": "insufficient_evidence|ambiguous_claim|tool_timeout|null"
}}
"""
