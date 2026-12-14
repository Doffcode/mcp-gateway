"""Frozen, CPU-only text cue for suggesting an advisory L4 review."""

import hashlib
import io
from pathlib import Path


THRESHOLD = 0.21554123606077386
MODEL_SHA256 = "b11113491d232b18a0d4d8c0f857200cea9351c9e86d8fc0b2cc812c264e6a74"


def schema_prose(value):
    if isinstance(value, dict):
        if isinstance(value.get("description"), str):
            yield value["description"]
        for field, obj in sorted(value.items()):
            if field in {"properties", "$defs", "definitions"} and isinstance(obj, dict):
                for name, schema in sorted(obj.items()):
                    yield name
                    yield from schema_prose(schema)
            elif isinstance(obj, (dict, list)):
                yield from schema_prose(obj)
    elif isinstance(value, list):
        for item in value:
            yield from schema_prose(item)


def review_text(tool: dict) -> str:
    heading = f"{tool['name']}\n{tool.get('description') or ''}"
    prose = " ".join(schema_prose(tool.get("inputSchema", {})))
    return f"{heading}\n{prose}" if prose else heading


class TextReviewCue:
    def __init__(self, artifact: Path):
        contents = artifact.read_bytes()
        if hashlib.sha256(contents).hexdigest() != MODEL_SHA256:
            raise ValueError("L4 text check artifact checksum mismatch")

        import joblib

        self.model = joblib.load(io.BytesIO(contents))

    def scores(self, tools: list[dict]) -> dict[str, float]:
        if not tools:
            return {}
        probabilities = self.model.predict_proba([review_text(tool) for tool in tools])[:, 1]
        return {tool["name"]: float(score) for tool, score in zip(tools, probabilities, strict=True)}
