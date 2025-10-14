from datetime import datetime, time

FEB_2 = datetime(2022, 2, 2, 22, 22, 22)
from unittest import TestCase

from default_commit_message import describe_day_of_week, describe_quarter_hour


class TestTimeDescriptions(TestCase):
    def test_describe_day_of_week(self):
        expected_day_of_week = "Wednesday"
        actual = describe_day_of_week(FEB_2)
        self.assertEqual(expected_day_of_week, actual)

class TestQuarterHours(TestCase):
    def test_0100(self):
        expected_quarter_hours = "one o'clock"
        one_o_clock = time(hour=1, minute=0, second=0, microsecond=0)
        actual = describe_quarter_hour(one_o_clock)

        self.assertEqual(expected_quarter_hours, actual)

    def test_0200(self):
        expected_quarter_hours = "two o'clock"
        two_o_clock = time(hour=2, minute=0, second=0, microsecond=0)
        actual = describe_quarter_hour(two_o_clock)
        self.assertEqual(expected_quarter_hours, actual)


