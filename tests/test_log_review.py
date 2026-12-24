import unittest

from lab.log_review import summarize


class SummarizeTests(unittest.TestCase):
    def test_counts_events_and_flags_threshold(self):
        lines = [
            "event=login_failed source=192.0.2.1",
            "event=login_failed source=192.0.2.1",
            "event=login_success source=192.0.2.2",
        ]
        events, flagged = summarize(lines, threshold=2)
        self.assertEqual(events, {"login_failed": 2, "login_success": 1})
        self.assertEqual(flagged, {"192.0.2.1": 2})

    def test_ignores_malformed_lines(self):
        events, flagged = summarize(["not a structured event", "event=login_success"])
        self.assertEqual(events, {"login_success": 1})
        self.assertEqual(flagged, {})

    def test_threshold_is_respected(self):
        lines = ["event=login_failed source=192.0.2.3"] * 2
        _, flagged = summarize(lines, threshold=3)
        self.assertEqual(flagged, {})


if __name__ == "__main__":
    unittest.main()
