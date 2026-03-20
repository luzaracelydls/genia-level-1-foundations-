from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import List

from src.schemas import AuditReport, Claim, ClaimResult, EvidenceSource
from src.tools.search_tool import SearchTool


def load_claims_from_json(path: Path) -> List[Claim]:
    raw = json.loads(path.read_text(encoding="utf-8"))
    return [Claim.model_validate(item) for item in raw]


def load_claims_from_text(path: Path) -> List[Claim]:
    lines = [ln.strip() for ln in path.read_text(encoding="utf-8").splitlines() if ln.strip()]
    claims: List[Claim] = []
    for idx, line in enumerate(lines, 1):
        claims.append(Claim(id=f"TXT-{idx:03d}", text=line, entities={}))
    return claims


def format_citation(source: EvidenceSource) -> str:
    return f"{source.title} ({source.publisher}, {source.date})"


def classify_claim(claim: Claim, evidence: List[EvidenceSource]) -> ClaimResult:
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


def verify_claim(claim: Claim, tool: SearchTool) -> ClaimResult:
    try:
        evidence = tool.search(claim)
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
    return classify_claim(claim, evidence)


def main() -> None:
    ap = argparse.ArgumentParser(description="Single-agent claim verification pipeline")
    ap.add_argument("--claims", help="Path to claims.json")
    ap.add_argument("--input", help="Path to line-delimited text claims")
    ap.add_argument("--evidence", default="data/evidence.json", help="Path to evidence.json")
    ap.add_argument("--results", default="out/results.json", help="Path to output results.json")
    ap.add_argument("--report", default="out/audit_report.md", help="Path to output audit_report.md")
    ap.add_argument("--timeout", type=float, default=2.0, help="Tool timeout in seconds")
    ap.add_argument("--retries", type=int, default=1, help="Tool retries on timeout")
    args = ap.parse_args()

    if not args.claims and not args.input:
        raise SystemExit("Provide either --claims <claims.json> or --input <claims.txt>")

    if args.claims:
        claims = load_claims_from_json(Path(args.claims))
    else:
        claims = load_claims_from_text(Path(args.input))

    tool = SearchTool(evidence_path=args.evidence, timeout_s=args.timeout, retries=args.retries)
    results = [verify_claim(claim, tool) for claim in claims]
    report = AuditReport(results=results)

    results_path = Path(args.results)
    report_path = Path(args.report)
    results_path.parent.mkdir(parents=True, exist_ok=True)
    report_path.parent.mkdir(parents=True, exist_ok=True)

    results_path.write_text(
        json.dumps([item.model_dump() for item in results], indent=2),
        encoding="utf-8",
    )
    report_path.write_text(report.to_markdown(), encoding="utf-8")

    print(f"Wrote JSON results to: {results_path}")
    print(f"Wrote Markdown report to: {report_path}")

if __name__ == "__main__":
    main()
