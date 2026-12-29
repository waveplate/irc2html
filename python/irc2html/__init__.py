"""Render IRC and ANSI text as HTML using the JavaScript renderer."""

import json
import subprocess
from pathlib import Path

__all__ = ["to_html", "to_html_document"]


def _render(text: str, document: bool, options: dict) -> str:
    package = Path(__file__).resolve().parent
    script = package / "_javascript" / "scripts" / "render-stdio.js"
    if not script.is_file():
        script = package.parents[1] / "scripts" / "render-stdio.js"

    result = subprocess.run(
        ["node", str(script)],
        input=json.dumps({"text": text, "document": document, "options": options}),
        encoding="utf-8",
        stdout=subprocess.PIPE,
        check=True,
    )
    return result.stdout


def to_html(text: str, **options) -> str:
    """Return an HTML fragment."""
    return _render(text, False, options)


def to_html_document(text: str, **options) -> str:
    """Return a complete HTML document with inline CSS."""
    return _render(text, True, options)
