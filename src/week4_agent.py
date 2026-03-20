from __future__ import annotations

import json
from pathlib import Path
from typing import List

from src.schemas import AuditReport, Claim, ClaimResult, EvidenceSource
from src.tools.search_tool import SearchTool


def load_claims(path: Path) -> List[Claim]:
    raw = json.loads(path.read_text(encoding="utf-8"))
    return [Claim.model_validate(item) for item in raw]


def format_citation(source: EvidenceSource) -> str:
    return f"{source.title} ({source.publisher}, {source.date})"


class SingleAgentVerifier:
    """Single-agent loop: ingest claims -> call tool -> classify -> emit outputs."""

    def __init__(self, tool: SearchTool):
        self.tool = tool

    def classify_claim(self, claim: Claim, evidence: List[EvidenceSource]) -> ClaimResult:
        if not evidence:
            return ClaimResult(
                claim_id=claim.id,
                claim_text=claim.text,
                classification="unverified",
                confidence=0.2,
                citations=[],
                rationale="No evidence snippets were retrieved for this claim.",
                failure_mode="insufficient_evidence",
            )

        support = [src for src in evidence if src.stance == "support"]
        contradict = [src for src in evidence if src.stance == "contradict"]
        neutral = [src for src in evidence if src.stance == "neutral"]
        citations = [format_citation(src) for src in evidence[:3]]

        if support and not contradict:
            confidence = min(0.95, 0.6 + 0.1 * len(support))
            return ClaimResult(
                claim_id=claim.id,
                claim_text=claim.text,
                classification="verified",
                confidence=confidence,
                citations=citations,
                rationale=f"Found {len(support)} supporting snippet(s) and no contradictions.",
            )

        if contradict and not support:
            confidence = min(0.95, 0.6 + 0.1 * len(contradict))
            return ClaimResult(
                claim_id=claim.id,
                claim_text=claim.text,
                classification="false",
                confidence=confidence,
                citations=citations,
                rationale=f"Found {len(contradict)} contradicting snippet(s) and no support.",
            )

        return ClaimResult(
            claim_id=claim.id,
            claim_text=claim.text,
            classification="unverified",
            confidence=0.45 if neutral else 0.5,
            citations=citations,
            rationale=(
                "Evidence is mixed or inconclusive "
                f"(support={len(support)}, contradict={len(contradict)}, neutral={len(neutral)})."
            ),
            failure_mode="ambiguous_claim" if support and contradict else "insufficient_evidence",
        )

    def verify_claim(self, claim: Claim) -> ClaimResult:
        try:
            # Tool-call step: simulated web-style lookup via SearchTool.
            evidence = self.tool.search(claim)
        except TimeoutError:
            return ClaimResult(
                claim_id=claim.id,
                claim_text=claim.text,
                classification="unverified",
                confidence=0.1,
                citations=[],
                rationale="Evidence retrieval timed out before snippets could be returned.",
                failure_mode="tool_timeout",
            )

        return self.classify_claim(claim, evidence)

    def run(self, claims: List[Claim]) -> AuditReport:
        results = []
        for claim in claims:
            results.append(self.verify_claim(claim))
        return AuditReport(results=results)
