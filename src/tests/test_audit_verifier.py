import unittest
from src.audit_verifier import (
    FindingRecord,
    sha256_bytes,
    summarize_anchors,
    validate_finding,
    validate_stage,
    verify_anchor,
)


class TestUpepAuditVerifier(unittest.TestCase):
    def test_sha256_and_anchor_verification(self):
        digest = sha256_bytes(b"upep-p01-shadow")
        self.assertEqual(len(digest), 64)
        self.assertTrue(verify_anchor(digest, digest.upper()))
        self.assertFalse(verify_anchor(digest, "0" * 64))

    def test_stage_fail_closed(self):
        self.assertTrue(validate_stage(1)["valid_basis"])
        self.assertTrue(validate_stage(24)["valid_basis"])
        cancelled = validate_stage(25)
        self.assertFalse(cancelled["valid_basis"])
        self.assertEqual(cancelled["reason"], "CANCELLED_UNAUTHORIZED_CORRECTION")

    def test_finding_axes_and_gate(self):
        ok = FindingRecord("H009", stage=7, confidence="confirmed", severity="high")
        res_ok = validate_finding(ok)
        self.assertTrue(res_ok["valid"])
        self.assertEqual(res_ok["gate"], "HOLD_HUMAN_GATE")

        blocked = FindingRecord("H025", stage=25, confidence="hypothesis", severity="low")
        res_blocked = validate_finding(blocked)
        self.assertFalse(res_blocked["valid"])
        self.assertEqual(res_blocked["gate"], "BLOCKED_FAIL_CLOSED")

    def test_anchor_summary(self):
        anchors = {
            "helm_1_24": "3ac2262d017ea7836805655fcd419adf0e92f9d39648ba74147a49deed92494a",
            "invalid": "abc",
        }
        summary = summarize_anchors(anchors)
        self.assertTrue(summary["helm_1_24"])
        self.assertFalse(summary["invalid"])


if __name__ == "__main__":
    unittest.main()
