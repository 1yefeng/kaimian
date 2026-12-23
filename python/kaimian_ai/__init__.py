"""Backward-compatible module alias for kaimian."""

from kaimian import (
    __version__,
    KAIMIAN_SITE,
    KAIMIAN_SCHOOL,
    KAIMIAN_REPO,
    KAIMIAN_GITEE,
    KAIMIAN_GITCODE,
    KAIMIAN_MODULES,
    calculate_offer_real_hourly,
    audit_resume_text,
)

__all__ = [
    "__version__",
    "KAIMIAN_SITE",
    "KAIMIAN_SCHOOL",
    "KAIMIAN_REPO",
    "KAIMIAN_GITEE",
    "KAIMIAN_GITCODE",
    "KAIMIAN_MODULES",
    "calculate_offer_real_hourly",
    "audit_resume_text",
]
