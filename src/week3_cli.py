from __future__ import annotations

import argparse
import json
from dataclasses import dataclass
from pathlib import Path


@dataclass
class CliConfig:
    input_path: Path
    output_path: Path
    operation: str
    meta_path: Path | None


def parse_args() -> CliConfig:
    parser = argparse.ArgumentParser(
        description="Week 3 mini CLI: read a file, transform content, and write output."
    )
    parser.add_argument("--input", required=True, help="Path to input text file")
    parser.add_argument("--output", required=True, help="Path to output file")
    parser.add_argument(
        "--operation",
        choices=["normalize", "number-lines", "json-claims"],
        default="normalize",
        help="Transformation to apply",
    )
    parser.add_argument(
        "--meta",
        help="Optional path to write execution metadata JSON",
    )
    args = parser.parse_args()

    return CliConfig(
        input_path=Path(args.input),
        output_path=Path(args.output),
        operation=args.operation,
        meta_path=Path(args.meta) if args.meta else None,
    )


def normalize_text(text: str) -> str:
    lines = [line.strip() for line in text.splitlines()]
    compact: list[str] = []
    blank_streak = 0
    for line in lines:
        if not line:
            blank_streak += 1
            if blank_streak > 1:
                continue
        else:
            blank_streak = 0
        compact.append(line)
    return "\n".join(compact).strip() + "\n"


def number_lines(text: str) -> str:
    lines = text.splitlines()
    return "\n".join(f"{idx:03d}: {line}" for idx, line in enumerate(lines, 1)) + "\n"


def to_json_claims(text: str) -> str:
    claims = []
    for idx, line in enumerate(text.splitlines(), 1):
        cleaned = line.strip()
        if not cleaned:
            continue
        claims.append(
            {
                "id": f"C-{idx:03d}",
                "text": cleaned,
                "entities": {},
            }
        )
    return json.dumps(claims, indent=2)


def transform(text: str, operation: str) -> str:
    if operation == "normalize":
        return normalize_text(text)
    if operation == "number-lines":
        return number_lines(text)
    if operation == "json-claims":
        return to_json_claims(text)
    raise ValueError(f"Unsupported operation: {operation}")


def build_metadata(config: CliConfig, input_text: str, output_text: str) -> dict:
    return {
        "input_path": str(config.input_path),
        "output_path": str(config.output_path),
        "operation": config.operation,
        "input_chars": len(input_text),
        "output_chars": len(output_text),
        "input_lines": len(input_text.splitlines()),
        "output_lines": len(output_text.splitlines()),
    }


def main() -> None:
    config = parse_args()
    input_text = config.input_path.read_text(encoding="utf-8")
    output_text = transform(input_text, config.operation)

    config.output_path.parent.mkdir(parents=True, exist_ok=True)
    config.output_path.write_text(output_text, encoding="utf-8")

    metadata = build_metadata(config, input_text, output_text)
    if config.meta_path:
        config.meta_path.parent.mkdir(parents=True, exist_ok=True)
        config.meta_path.write_text(json.dumps(metadata, indent=2), encoding="utf-8")

    print("Week 3 CLI finished successfully")
    print(json.dumps(metadata, indent=2))


if __name__ == "__main__":
    main()
