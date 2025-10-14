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

    def test_0110(self):
        expected_quarter_hours = "one o'clock"
        one_ten = time(hour=1, minute=10)
        actual = describe_quarter_hour(one_ten)

    def test_0200(self):
        expected_quarter_hours = "two o'clock"
        two_o_clock = time(hour=2, minute=0, second=0, microsecond=0)
        actual = describe_quarter_hour(two_o_clock)
        self.assertEqual(expected_quarter_hours, actual)

    def test_0214(self):
        expected_quarter_hours = "two o'clock"
        two_fourteen = time(hour=2, minute=14)
        actual = describe_quarter_hour(two_fourteen)
        self.assertEqual(expected_quarter_hours, actual)

    def test_0315(self):
        expected_quarter_hours = "quarter past three"
        three_fifteen = time(hour=3, minute=15)
        actual = describe_quarter_hour(three_fifteen)
        self.assertEqual(expected_quarter_hours, actual)

    def test_0416(self):
        expected_quarter_hours = "quarter past four"
        four_sixteen = time(hour=4, minute=16)
        actual = describe_quarter_hour(four_sixteen)
        self.assertEqual(expected_quarter_hours, actual)

    def test_0529(self):
        expected_quarter_hours = "quarter past five"
        five_twenty_nine = time(hour=5, minute=29)
        actual = describe_quarter_hour(five_twenty_nine)
        self.assertEqual(expected_quarter_hours, actual)

    def test_0630(self):
        expected_quarter_hours = "half past six"
        six_thirty = time(hour=6, minute=30)
        actual = describe_quarter_hour(six_thirty)
        self.assertEqual(expected_quarter_hours, actual)

    def test_0731(self):
        expected_quarter_hours = "half past seven"
        seven_thirty_one = time(hour=7, minute=31)
        actual = describe_quarter_hour(seven_thirty_one)
        self.assertEqual(expected_quarter_hours, actual)

    def test_0844(self):
        expected_quarter_hours = "half past eight"
        eight_forty_four = time(hour=8, minute=44)
        actual = describe_quarter_hour(eight_forty_four)
        self.assertEqual(expected_quarter_hours, actual)

    def test_0945(self):
        expected_quarter_hours = "quarter to ten"
        nine_forty_five = time(hour=9, minute=45)
        actual = describe_quarter_hour(nine_forty_five)
        self.assertEqual(expected_quarter_hours, actual)

    def test_1046(self):
        expected_quarter_hours = "quarter to eleven"
        ten_forty_six = time(hour=10, minute=46)
        actual = describe_quarter_hour(ten_forty_six)
        self.assertEqual(expected_quarter_hours, actual)

    def test_1157(self):
        expected_quarter_hours = "quarter to noon"
        eleven_fifty_seven = time(hour=11, minute=57)
        actual = describe_quarter_hour(eleven_fifty_seven)
        self.assertEqual(expected_quarter_hours, actual)

    def test_1259(self):
        expected_quarter_hours = "quarter to thirteen"
        twelve_fifty_nine = time(hour=12, minute=59)
        actual = describe_quarter_hour(twelve_fifty_nine)
        self.assertEqual(expected_quarter_hours, actual)

    def test_1301(self):
        expected_quarter_hours = "thirteen o'clock"
        thirteen_oh_one = time(hour=13, minute=1)
        actual = describe_quarter_hour(thirteen_oh_one)
        self.assertEqual(expected_quarter_hours, actual)

    def test_2359(self):
        expected_quarter_hours = "quarter to midnight"
        twenty_three_fifty_nine = time(hour=23, minute=59)
        actual = describe_quarter_hour(twenty_three_fifty_nine)
        self.assertEqual(expected_quarter_hours, actual)

    def test_2400(self):
        expected_quarter_hours = "midnight"
        twenty_four_hundred_hours = time(hour=0, minute=0)
        actual = describe_quarter_hour(twenty_four_hundred_hours)
        self.assertEqual(expected_quarter_hours, actual)

    def test_1218(self):
        expected_quarter_hours = "quarter past noon"
        twelve_eighteen = time(hour=12, minute=18)
        actual = describe_quarter_hour(twelve_eighteen)


