import unittest
from datetime import UTC, datetime, timedelta

from chamados.application import ExamDeadline, RegularDeadline
from chamados.domain import Severity

OPENED_AT = datetime(2026, 11, 24, 12, tzinfo=UTC)

EXPECTED = {
    RegularDeadline(): {
        Severity.HIGH: timedelta(hours=4),
        Severity.MEDIUM: timedelta(hours=12),
        Severity.LOW: timedelta(hours=24),
    },
    ExamDeadline(): {
        Severity.HIGH: timedelta(minutes=30),
        Severity.MEDIUM: timedelta(hours=3),
        Severity.LOW: timedelta(hours=24),
    },
}


class DeadlinePolicyTest(unittest.TestCase):
    def test_every_policy_answers_every_severity(self):
        for policy, durations in EXPECTED.items():
            for severity in Severity:
                with self.subTest(policy=policy.name, severity=severity):
                    expected = OPENED_AT + durations[severity]
                    self.assertEqual(policy.deadline(severity, OPENED_AT), expected)

    def test_deadline_is_after_opening(self):
        for policy in EXPECTED:
            for severity in Severity:
                with self.subTest(policy=policy.name, severity=severity):
                    self.assertGreater(policy.deadline(severity, OPENED_AT), OPENED_AT)


if __name__ == "__main__":
    unittest.main()
