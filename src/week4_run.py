from __future__ import annotations

import argparse
import json
from pathlib import Path

from src.week4_agent import SingleAgentVerifier, load_claims
from src.tools.search_tool import SearchTool


def main() -> None:
    parser = argparse.ArgumentParser(description="Week 4 single-agent claim verifier")
    parser.add_argument("--claims", default="data/claims.json", help="Path to claims.json")
    parser.add_argument("--evidence", default="data/evidence.json", help="Path to evidence.json")
    parser.add_argument("--results", default="out/week4/results.json", help="Path to results.json")
    parser.add_argument("--report", default="out/week4/audit_report.md", help="Path to audit_report.md")
    parser.add_argument("--timeout", type=float, default=2.0, help="Tool timeout in seconds")
    parser.add_argument("--retries", type=int, default=1, help="Tool retries on timeout")
    args = parser.parse_args()

    claims = load_claims(Path(args.claims))
    tool = SearchTool(evidence_path=args.evidence, timeout_s=args.timeout, retries=args.retries)
    agent = SingleAgentVerifier(tool)
    report = agent.run(claims)

    results_path = Path(args.results)
    report_path = Path(args.report)
    results_path.parent.mkdir(parents=True, exist_ok=True)
    report_path.parent.mkdir(parents=True, exist_ok=True)

    results_path.write_text(
        json.dumps([item.model_dump() for item in report.results], indent=2),
        encoding="utf-8",
    )
    report_path.write_text(report.to_markdown(), encoding="utf-8")

    print(f"Wrote JSON results to: {results_path}")
    print(f"Wrote Markdown report to: {report_path}")


if __name__ == "__main__":
    main()
