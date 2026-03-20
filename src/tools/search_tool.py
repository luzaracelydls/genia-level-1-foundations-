from __future__ import annotations

import json
import time
from pathlib import Path
from typing import Dict, List

from src.schemas import Claim, EvidenceRecord, EvidenceSource


class SearchTool:
    """Local deterministic evidence lookup tool with retry/timeout semantics."""

    def __init__(
        self,
        evidence_path: str | None = None,
        timeout_s: float = 2.0,
        retries: int = 1,
        simulate_latency_s: float = 0.0,
    ):
        self.evidence_path = evidence_path
        self.timeout_s = timeout_s
        self.retries = max(0, retries)
        self.simulate_latency_s = max(0.0, simulate_latency_s)
        self.by_claim_id: Dict[str, List[EvidenceSource]] = {}
        self.all_sources: List[EvidenceSource] = []
        if evidence_path:
            self._load_evidence(Path(evidence_path))

    def _load_evidence(self, path: Path) -> None:
        if not path.exists():
            return
        raw = json.loads(path.read_text(encoding="utf-8"))
        records = [EvidenceRecord.model_validate(item) for item in raw]
        for rec in records:
            self.by_claim_id[rec.claim_id] = rec.sources
            self.all_sources.extend(rec.sources)

    def _lexical_lookup(self, claim_text: str) -> List[EvidenceSource]:
        claim_terms = set(token.strip(".,:%()\"'").lower() for token in claim_text.split())
        claim_terms = {t for t in claim_terms if t and len(t) > 3}
        if not claim_terms:
            return []

        scored: List[tuple[int, EvidenceSource]] = []
        for src in self.all_sources:
            snippet_terms = set(token.strip(".,:%()\"'").lower() for token in src.snippet.split())
            overlap = len(claim_terms.intersection(snippet_terms))
            if overlap >= 2:
                scored.append((overlap, src))

        scored.sort(key=lambda x: x[0], reverse=True)
        return [src for _, src in scored[:3]]

    def search(self, claim: Claim) -> List[EvidenceSource]:
        last_error: Exception | None = None
        for _ in range(self.retries + 1):
            started = time.monotonic()
            try:
                if "[TIMEOUT]" in claim.text:
                    raise TimeoutError("Forced timeout marker found in claim text.")

                if self.simulate_latency_s > 0:
                    time.sleep(min(self.simulate_latency_s, self.timeout_s + 0.1))

                elapsed = time.monotonic() - started
                if elapsed > self.timeout_s:
                    raise TimeoutError(
                        f"Evidence lookup exceeded timeout ({self.timeout_s:.2f}s)."
                    )

                if claim.id in self.by_claim_id:
                    return list(self.by_claim_id[claim.id])

                return self._lexical_lookup(claim.text)

            except TimeoutError as exc:
                last_error = exc

        if last_error:
            raise last_error
        return []
