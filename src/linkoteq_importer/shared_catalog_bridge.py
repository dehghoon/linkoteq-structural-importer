"""Core-hosted catalog reader, opt-in to avoid changing existing SAP/IFC mapping.

Importer's existing catalog_sync.py remains the approved analysis-envelope gate.
This bridge reads Core catalog transport snapshots without performing automatic
property conversion or approval.
"""
from __future__ import annotations

from typing import Any


def read_core_catalog(payload: bytes, manifest: dict[str, Any], *,
                      approved_core_commit: str, approved_catalog_id: str):
    """Return shared Core CatalogSnapshot, or fail closed without the package."""
    try:
        from linkoteq_shared_catalog import verify_catalog
    except ImportError as exc:
        raise RuntimeError("Core shared catalog reader is not installed") from exc
    return verify_catalog(payload, manifest,
                          expected_core_commit=approved_core_commit,
                          expected_catalog_id=approved_catalog_id)


def require_approved_catalog(snapshot) -> None:
    """Status gate is additional to, never a substitute for engineering review."""
    try:
        from linkoteq_shared_catalog import require_engineering_scope
    except ImportError as exc:
        raise RuntimeError("Core shared catalog reader is not installed") from exc
    require_engineering_scope(snapshot)
