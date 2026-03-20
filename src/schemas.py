from __future__ import annotations

from typing import Any, Dict, List, Literal, Optional

from pydantic import BaseModel, Field

Classification = Literal["verified", "false", "unverified"]
EvidenceStance = Literal["support", "contradict", "neutral"]


class Claim(BaseModel):
    id: str
    text: str
    entities: Dict[str, Any] = Field(default_factory=dict)
    expected_label: Optional[Classification] = None


class EvidenceSource(BaseModel):
    title: str
    publisher: str
    date: str
    snippet: str
    url: str
    stance: EvidenceStance = "neutral"


class EvidenceRecord(BaseModel):
    claim_id: str
    sources: List[EvidenceSource] = Field(default_factory=list)


class ClaimResult(BaseModel):
    claim_id: str
    claim_text: str
    classification: Classification
    confidence: float
    citations: List[str] = Field(default_factory=list)
    rationale: str
    failure_mode: Optional[str] = None


class AuditReport(BaseModel):
    results: List[ClaimResult]

    def summary(self) -> Dict[str, int]:
        counts: Dict[str, int] = {"verified": 0, "false": 0, "unverified": 0}
        for item in self.results:
            counts[item.classification] += 1
        return counts

    def to_markdown(self) -> str:
        counts = self.summary()
        lines = [
            "# Audit Report",
            "",
            "## Summary",
            f"- Verified: {counts['verified']}",
            f"- False: {counts['false']}",
            f"- Unverified: {counts['unverified']}",
            f"- Total: {len(self.results)}",
            "",
            "## Claim Results",
            "",
        ]

        for i, item in enumerate(self.results, 1):
            lines.append(f"### {i}. {item.claim_id}: {item.claim_text}")
            lines.append(f"- Classification: {item.classification}")
            lines.append(f"- Confidence: {item.confidence:.2f}")
            if item.failure_mode:
                lines.append(f"- Failure mode: {item.failure_mode}")
            if item.citations:
                lines.append(f"- Citations: {', '.join(item.citations)}")
            lines.append(f"- Rationale: {item.rationale}")
            lines.append("")

        return "\n".join(lines)
