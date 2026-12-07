"""Data models for kredo-constitution-veto-gate."""

from __future__ import annotations

from dataclasses import dataclass, field
from enum import StrEnum
from typing import Any


class Severity(StrEnum):
    """Finding severity levels."""

    ERROR = "error"
    WARNING = "warning"
    INFO = "info"


class GateDecision(StrEnum):
    """Constitutional governance gate outcome."""

    ALLOW = "allow"
    VETO = "veto"


@dataclass(frozen=True, slots=True)
class RuleFinding:
    """Single deterministic governance finding."""

    rule_id: str
    severity: Severity
    message: str
    pillar: str

    def to_dict(self) -> dict[str, Any]:
        """Serialize finding to dictionary."""
        return {
            "rule_id": self.rule_id,
            "severity": self.severity.value,
            "message": self.message,
            "pillar": self.pillar,
        }


@dataclass(frozen=True, slots=True)
class GovernanceReport:
    """Complete 5-pillar constitutional governance evaluation report."""

    decision: GateDecision
    kredo_score: int
    vetoed: bool
    findings: tuple[RuleFinding, ...] = field(default_factory=tuple)
    receipt_sha256: str = ""
    rules_evaluated: tuple[str, ...] = field(default_factory=tuple)

    @property
    def error_count(self) -> int:
        """Count error-level findings."""
        return sum(1 for f in self.findings if f.severity == Severity.ERROR)

    def to_dict(self) -> dict[str, Any]:
        """Serialize report to dictionary."""
        return {
            "decision": self.decision.value,
            "kredo_score": self.kredo_score,
            "vetoed": self.vetoed,
            "error_count": self.error_count,
            "rules_evaluated": list(self.rules_evaluated),
            "findings": [f.to_dict() for f in self.findings],
            "receipt_sha256": self.receipt_sha256,
        }
