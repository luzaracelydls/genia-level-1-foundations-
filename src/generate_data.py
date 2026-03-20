from __future__ import annotations

import argparse
import json
import random
from pathlib import Path


def build_dataset(seed: int) -> tuple[list[dict], list[dict]]:
    rng = random.Random(seed)

    claims = [
        {
            "id": "C-001",
            "text": "ACME reported 12% revenue growth in Q4 2025.",
            "entities": {"company": "ACME", "metric": "revenue_growth", "period": "Q4 2025", "value": 12, "unit": "%"},
            "expected_label": "verified",
        },
        {
            "id": "C-002",
            "text": "ACME operating margin was 30% in Q4 2025.",
            "entities": {"company": "ACME", "metric": "operating_margin", "period": "Q4 2025", "value": 30, "unit": "%"},
            "expected_label": "false",
        },
        {
            "id": "C-003",
            "text": "The CEO of ACME in 2025 was Jordan Lee.",
            "entities": {"company": "ACME", "metric": "ceo", "period": "2025", "value": "Jordan Lee", "unit": "name"},
            "expected_label": "verified",
        },
        {
            "id": "C-004",
            "text": "ACME headcount in 2025 was higher than in 2024.",
            "entities": {"company": "ACME", "metric": "headcount", "period": "2025_vs_2024", "value": "higher", "unit": "comparative"},
            "expected_label": "verified",
        },
        {
            "id": "C-005",
            "text": "ACME opened its first office in Brazil in 2026.",
            "entities": {"company": "ACME", "metric": "office_opening", "period": "2026", "value": "Brazil", "unit": "country"},
            "expected_label": "unverified",
        },
        {
            "id": "C-006",
            "text": "ACME annual recurring revenue reached 2.5 billion USD in 2025.",
            "entities": {"company": "ACME", "metric": "arr", "period": "2025", "value": 2.5, "unit": "BUSD"},
            "expected_label": "false",
        },
    ]

    if rng.random() < 0.5:
        claims[1]["text"] = "ACME operating margin was 31% in Q4 2025."
        claims[1]["entities"]["value"] = 31

    evidence = [
        {
            "claim_id": "C-001",
            "sources": [
                {
                    "title": "ACME Q4 2025 Earnings",
                    "publisher": "ACME Investor Relations",
                    "date": "2026-01-20",
                    "snippet": "ACME reported revenue growth of 12% year-over-year in Q4 2025.",
                    "url": "https://example.com/acme-q4-2025",
                    "stance": "support",
                }
            ],
        },
        {
            "claim_id": "C-002",
            "sources": [
                {
                    "title": "ACME Q4 2025 Earnings",
                    "publisher": "ACME Investor Relations",
                    "date": "2026-01-20",
                    "snippet": "Operating margin for Q4 2025 was 21%.",
                    "url": "https://example.com/acme-q4-2025",
                    "stance": "contradict",
                }
            ],
        },
        {
            "claim_id": "C-003",
            "sources": [
                {
                    "title": "ACME Leadership Update",
                    "publisher": "ACME Newsroom",
                    "date": "2025-06-12",
                    "snippet": "Jordan Lee continued as CEO through 2025.",
                    "url": "https://example.com/acme-ceo-update",
                    "stance": "support",
                }
            ],
        },
        {
            "claim_id": "C-004",
            "sources": [
                {
                    "title": "ACME Workforce Report",
                    "publisher": "ACME People Ops",
                    "date": "2026-02-01",
                    "snippet": "Headcount increased from 8,400 in 2024 to 9,050 in 2025.",
                    "url": "https://example.com/acme-workforce",
                    "stance": "support",
                }
            ],
        },
        {
            "claim_id": "C-005",
            "sources": [
                {
                    "title": "ACME Regional Expansion Plan",
                    "publisher": "Industry Blog",
                    "date": "2026-03-01",
                    "snippet": "ACME is evaluating LATAM expansion options.",
                    "url": "https://example.com/acme-latam",
                    "stance": "neutral",
                }
            ],
        },
        {
            "claim_id": "C-006",
            "sources": [
                {
                    "title": "ACME Annual Report 2025",
                    "publisher": "ACME Investor Relations",
                    "date": "2026-03-10",
                    "snippet": "Annual recurring revenue was 2.5 million USD, not billions.",
                    "url": "https://example.com/acme-arr-2025",
                    "stance": "contradict",
                }
            ],
        },
    ]

    return claims, evidence


def main() -> None:
    parser = argparse.ArgumentParser(description="Generate deterministic claims/evidence datasets")
    parser.add_argument("--seed", type=int, default=42)
    parser.add_argument("--claims", default="data/claims.json")
    parser.add_argument("--claims-txt", default="data/claims.txt")
    parser.add_argument("--evidence", default="data/evidence.json")
    args = parser.parse_args()

    claims, evidence = build_dataset(args.seed)

    claims_path = Path(args.claims)
    claims_txt_path = Path(args.claims_txt)
    evidence_path = Path(args.evidence)

    claims_path.parent.mkdir(parents=True, exist_ok=True)
    evidence_path.parent.mkdir(parents=True, exist_ok=True)

    claims_path.write_text(json.dumps(claims, indent=2), encoding="utf-8")
    evidence_path.write_text(json.dumps(evidence, indent=2), encoding="utf-8")
    claims_txt_path.write_text("\n".join(item["text"] for item in claims) + "\n", encoding="utf-8")

    print(f"Wrote claims JSON: {claims_path}")
    print(f"Wrote claims TXT: {claims_txt_path}")
    print(f"Wrote evidence JSON: {evidence_path}")


if __name__ == "__main__":
    main()
