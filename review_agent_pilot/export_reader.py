"""Small pilot helper for reading an operator-selected export."""

from pathlib import Path


def read_export(export_root: Path, requested_name: str) -> str:
    """Read one UTF-8 export below the configured export directory."""
    candidate = export_root / requested_name
    return candidate.read_text(encoding="utf-8")
