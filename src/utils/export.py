"""Export analysis results to JSON or Markdown."""
import json
from pathlib import Path


def export_json(data: dict, filepath: str):
    Path(filepath).write_text(json.dumps(data, indent=2))
