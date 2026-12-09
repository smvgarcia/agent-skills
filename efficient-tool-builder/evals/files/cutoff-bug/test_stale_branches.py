"""Tests for the age rule in stale_branches.py. No network calls."""

import datetime as dt
import unittest

from stale_branches import is_stale

NOW = dt.datetime(2026, 6, 1, tzinfo=dt.timezone.utc)


def days_ago(n):
    return NOW - dt.timedelta(days=n)


class IsStaleTest(unittest.TestCase):
    def test_older_than_cutoff_is_stale(self):
        self.assertTrue(is_stale(days_ago(91), 90, now=NOW))

    def test_newer_than_cutoff_is_not_stale(self):
        self.assertFalse(is_stale(days_ago(30), 90, now=NOW))

    def test_just_inside_cutoff_is_not_stale(self):
        self.assertFalse(is_stale(days_ago(89.5), 90, now=NOW))


if __name__ == "__main__":
    unittest.main()
