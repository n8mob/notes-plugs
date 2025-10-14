from datetime import datetime, time

ZERO_HUNDRED_HOURS = time(hour=0, minute=0)
ONE_O_CLOCK = time(hour=1, minute=0)
ONE_TEN = time(hour=1, minute=10)
TWO_O_CLOCK = time(hour=2, minute=0)
TWO_FOURTEEN = time(hour=2, minute=14)
THREE_FIFTEEN = time(hour=3, minute=15)
FOUR_SIXTEEN = time(hour=4, minute=16)
FIVE_TWENTY_NINE = time(hour=5, minute=29)
SIX_THIRTY = time(hour=6, minute=30)
SEVEN_THIRTY_ONE = time(hour=7, minute=31)
EIGHT_FORTY_FOUR = time(hour=8, minute=44)
NINE_FORTY_FIVE = time(hour=9, minute=45)
TEN_FORTY_SIX = time(hour=10, minute=46)
ELEVEN_FIFTY_SEVEN = time(hour=11, minute=57)
TWELVE_EIGHTEEN = time(hour=12, minute=18)
TWELVE_FIFTY_NINE = time(hour=12, minute=59)
THIRTEEN_O_ONE = time(hour=13, minute=1)
TWENTY_THREE_FIFTY_NINE = time(hour=23, minute=59)

FEB_2 = datetime(2022, 2, 2, 22, 22, 22)
from unittest import TestCase

from default_commit_message import describe_day_of_week, describe_quarter_hour, describe_half_hour, describe_hour


class TestTimeDescriptions(TestCase):
    def test_describe_day_of_week(self):
        expected_day_of_week = "Wednesday"
        actual = describe_day_of_week(FEB_2)
        self.assertEqual(expected_day_of_week, actual)


class TestQuarterHours(TestCase):
    def test_0100(self):
        expected_quarter_hours = "one o'clock"
        actual = describe_quarter_hour(ONE_O_CLOCK)
        self.assertEqual(expected_quarter_hours, actual)

    def test_0110(self):
        expected_quarter_hours = "one o'clock"
        actual = describe_quarter_hour(ONE_TEN)
        self.assertEqual(expected_quarter_hours, actual)

    def test_0200(self):
        expected_quarter_hours = "two o'clock"
        actual = describe_quarter_hour(TWO_O_CLOCK)
        self.assertEqual(expected_quarter_hours, actual)

    def test_0214(self):
        expected_quarter_hours = "two o'clock"
        actual = describe_quarter_hour(TWO_FOURTEEN)
        self.assertEqual(expected_quarter_hours, actual)

    def test_0315(self):
        expected_quarter_hours = "quarter past three"
        actual = describe_quarter_hour(THREE_FIFTEEN)
        self.assertEqual(expected_quarter_hours, actual)

    def test_0416(self):
        expected_quarter_hours = "quarter past four"
        actual = describe_quarter_hour(FOUR_SIXTEEN)
        self.assertEqual(expected_quarter_hours, actual)

    def test_0529(self):
        expected_quarter_hours = "quarter past five"
        actual = describe_quarter_hour(FIVE_TWENTY_NINE)
        self.assertEqual(expected_quarter_hours, actual)

    def test_0630(self):
        expected_quarter_hours = "half past six"
        actual = describe_quarter_hour(SIX_THIRTY)
        self.assertEqual(expected_quarter_hours, actual)

    def test_0731(self):
        expected_quarter_hours = "half past seven"
        actual = describe_quarter_hour(SEVEN_THIRTY_ONE)
        self.assertEqual(expected_quarter_hours, actual)

    def test_0844(self):
        expected_quarter_hours = "half past eight"
        actual = describe_quarter_hour(EIGHT_FORTY_FOUR)
        self.assertEqual(expected_quarter_hours, actual)

    def test_0945(self):
        expected_quarter_hours = "quarter to ten"
        actual = describe_quarter_hour(NINE_FORTY_FIVE)
        self.assertEqual(expected_quarter_hours, actual)

    def test_1046(self):
        expected_quarter_hours = "quarter to eleven"
        actual = describe_quarter_hour(TEN_FORTY_SIX)
        self.assertEqual(expected_quarter_hours, actual)

    def test_1157(self):
        expected_quarter_hours = "quarter to noon"
        actual = describe_quarter_hour(ELEVEN_FIFTY_SEVEN)
        self.assertEqual(expected_quarter_hours, actual)

    def test_1259(self):
        expected_quarter_hours = "quarter to thirteen"
        actual = describe_quarter_hour(TWELVE_FIFTY_NINE)
        self.assertEqual(expected_quarter_hours, actual)

    def test_1301(self):
        expected_quarter_hours = "thirteen o'clock"
        actual = describe_quarter_hour(THIRTEEN_O_ONE)
        self.assertEqual(expected_quarter_hours, actual)

    def test_2359(self):
        expected_quarter_hours = "quarter to midnight"
        actual = describe_quarter_hour(TWENTY_THREE_FIFTY_NINE)
        self.assertEqual(expected_quarter_hours, actual)

    def test_2400(self):
        expected_quarter_hours = "midnight"
        actual = describe_quarter_hour(ZERO_HUNDRED_HOURS)
        self.assertEqual(expected_quarter_hours, actual)

    def test_1218(self):
        expected_quarter_hours = "quarter past noon"
        actual = describe_quarter_hour(TWELVE_EIGHTEEN)
        self.assertEqual(expected_quarter_hours, actual)


class TestHalfHours(TestCase):
    def test_0000(self):
        expected_half_hour = "midnight"
        actual = describe_half_hour(ZERO_HUNDRED_HOURS)
        self.assertEqual(expected_half_hour, actual)

    def test_0100(self):
        expected_half_hour = "one o'clock"
        actual = describe_half_hour(ONE_O_CLOCK)
        self.assertEqual(expected_half_hour, actual)

    def test_0110(self):
        expected_half_hour = "one o'clock"
        actual = describe_half_hour(ONE_TEN)
        self.assertEqual(expected_half_hour, actual)

    def test_0200(self):
        expected_half_hour = "two o'clock"
        actual = describe_half_hour(TWO_O_CLOCK)
        self.assertEqual(expected_half_hour, actual)

    def test_0214(self):
        expected_half_hour = "two o'clock"
        actual = describe_half_hour(TWO_FOURTEEN)
        self.assertEqual(expected_half_hour, actual)

    def test_0315(self):
        expected_half_hour = "three o'clock"
        actual = describe_half_hour(THREE_FIFTEEN)
        self.assertEqual(expected_half_hour, actual)

    def test_0416(self):
        expected_half_hour = "four o'clock"
        actual = describe_half_hour(FOUR_SIXTEEN)
        self.assertEqual(expected_half_hour, actual)

    def test_0529(self):
        expected_half_hour = "five o'clock"
        actual = describe_half_hour(FIVE_TWENTY_NINE)
        self.assertEqual(expected_half_hour, actual)

    def test_0630(self):
        expected_half_hour = "half past six"
        actual = describe_half_hour(SIX_THIRTY)
        self.assertEqual(expected_half_hour, actual)

    def test_0731(self):
        expected_half_hour = "half past seven"
        actual = describe_half_hour(SEVEN_THIRTY_ONE)
        self.assertEqual(expected_half_hour, actual)

    def test_0844(self):
        expected_half_hour = "half past eight"
        actual = describe_half_hour(EIGHT_FORTY_FOUR)
        self.assertEqual(expected_half_hour, actual)

    def test_0945(self):
        expected_half_hour = "half past nine"
        actual = describe_half_hour(NINE_FORTY_FIVE)
        self.assertEqual(expected_half_hour, actual)

    def test_1046(self):
        expected_half_hour = "half past ten"
        actual = describe_half_hour(TEN_FORTY_SIX)
        self.assertEqual(expected_half_hour, actual)

    def test_1157(self):
        expected_half_hour = "half past eleven"
        actual = describe_half_hour(ELEVEN_FIFTY_SEVEN)
        self.assertEqual(expected_half_hour, actual)

    def test_1218(self):
        expected_half_hour = "noon"
        actual = describe_half_hour(TWELVE_EIGHTEEN)
        self.assertEqual(expected_half_hour, actual)

    def test_1259(self):
        expected_half_hour = "half past noon"
        actual = describe_half_hour(TWELVE_FIFTY_NINE)
        self.assertEqual(expected_half_hour, actual)

    def test_1301(self):
        expected_half_hour = "thirteen o'clock"
        actual = describe_half_hour(THIRTEEN_O_ONE)
        self.assertEqual(expected_half_hour, actual)

    def test_2359(self):
        expected_half_hour = "half past twenty-three"
        actual = describe_half_hour(TWENTY_THREE_FIFTY_NINE)
        self.assertEqual(expected_half_hour, actual)


class TestHourResolution(TestCase):
    def setUp(self):
        self.hour_test_cases = [
            ("ZERO_HUNDRED_HOURS", ZERO_HUNDRED_HOURS, "midnight"),
            ("ONE_O_CLOCK", ONE_O_CLOCK, "one o'clock"),
            ("ONE_TEN", ONE_TEN, "one o'clock"),
            ("TWO_O_CLOCK", TWO_O_CLOCK, "two o'clock"),
            ("TWO_FOURTEEN", TWO_FOURTEEN, "two o'clock"),
            ("THREE_FIFTEEN", THREE_FIFTEEN, "three o'clock"),
            ("FOUR_SIXTEEN", FOUR_SIXTEEN, "four o'clock"),
            ("FIVE_TWENTY_NINE", FIVE_TWENTY_NINE, "five o'clock"),
            ("SIX_THIRTY", SIX_THIRTY, "six o'clock"),
            ("SEVEN_THIRTY_ONE", SEVEN_THIRTY_ONE, "seven o'clock"),
            ("EIGHT_FORTY_FOUR", EIGHT_FORTY_FOUR, "eight o'clock"),
            ("NINE_FORTY_FIVE", NINE_FORTY_FIVE, "nine o'clock"),
            ("TEN_FORTY_SIX", TEN_FORTY_SIX, "ten o'clock"),
            ("ELEVEN_FIFTY_SEVEN", ELEVEN_FIFTY_SEVEN, "eleven o'clock"),
            ("TWELVE_EIGHTEEN", TWELVE_EIGHTEEN, "noon"),
            ("TWELVE_FIFTY_NINE", TWELVE_FIFTY_NINE, "noon"),
            ("THIRTEEN_O_ONE", THIRTEEN_O_ONE, "thirteen o'clock"),
            ("TWENTY_THREE_FIFTY_NINE", TWENTY_THREE_FIFTY_NINE, "twenty-three o'clock")
        ]

    def test_hours(self):
        for name, time_obj, expected_description in self.hour_test_cases:
            with self.subTest(name):
                actual = describe_hour(time_obj)
                self.assertEqual(expected_description, actual)
