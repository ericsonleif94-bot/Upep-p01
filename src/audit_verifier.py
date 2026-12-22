import hashlib
import re
from dataclasses import dataclass
from typing import Dict, Iterable, List, Optional

SHA256_RE = re.compile(r"^[0-9a-f]{64}$")

VALID_CONFIDENCE = {
    "confirmed",
    "probable",
    "hypothesis",
    "unconfirmed",
    "refuted",
}

VALID_SEVERITY = {
    "critical",
    "high",
    "medium",
    "low",
    "undetermined",
}


@dataclass(frozen=True)
class FindingRecord:
    finding_id: str
    stage: int
    confidence: str
    severity: str
    authorized_correction: bool = False


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def verify_anchor(expected_hex: str, observed_hex: str) -> bool:
    return (
        bool(SHA256_RE.match(expected_hex.strip().lower()))
        and expected_hex.strip().lower() == observed_hex.strip().lower()
    )


def validate_stage(stage: int, cancelled_stages: Iterable[int] = (25, 26, 27, 28)) -> Dict[str, object]:
    cancelled = set(cancelled_stages)
    if stage in cancelled:
        return {
            "stage": stage,
            "valid_basis": False,
            "reason": "CANCELLED_UNAUTHORIZED_CORRECTION",
        }
    if stage < 1 or stage > 24:
        return {
            "stage": stage,
            "valid_basis": False,
            "reason": "OUT_OF_DECLARED_SCOPE",
        }
    return {
        "stage": stage,
        "valid_basis": True,
        "reason": "VALID_SHADOW_RECORD",
    }


def validate_finding(record: FindingRecord) -> Dict[str, object]:
    errors: List[str] = []
    if record.confidence not in VALID_CONFIDENCE:
        errors.append("invalid_confidence")
    if record.severity not in VALID_SEVERITY:
        errors.append("invalid_severity")

    stage_status = validate_stage(record.stage)
    if not stage_status["valid_basis"]:
        errors.append(str(stage_status["reason"]))

    gate = "HOLD_HUMAN_GATE"
    if record.authorized_correction and not errors:
        gate = "AUTHORIZED_FOR_REVIEW"
    elif errors:
        gate = "BLOCKED_FAIL_CLOSED"

    return {
        "finding_id": record.finding_id,
        "valid": len(errors) == 0,
        "errors": errors,
        "gate": gate,
    }


def summarize_anchors(anchors: Dict[str, str]) -> Dict[str, Optional[bool]]:
    return {
        name: bool(SHA256_RE.match(digest.strip().lower()))
        for name, digest in anchors.items()
    }
