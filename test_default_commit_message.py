from datetime import datetime, time

# Test time constants with their names
TIME_CONSTANTS = [
    ("ZERO_HUNDRED_HOURS", time(hour=0, minute=0)),
    ("ONE_O_CLOCK", time(hour=1, minute=0)),
    ("ONE_TEN", time(hour=1, minute=10)),
    ("TWO_O_CLOCK", time(hour=2, minute=0)),
    ("TWO_FOURTEEN", time(hour=2, minute=14)),
    ("THREE_FIFTEEN", time(hour=3, minute=15)),
    ("FOUR_SIXTEEN", time(hour=4, minute=16)),
    ("FIVE_TWENTY_NINE", time(hour=5, minute=29)),
    ("SIX_THIRTY", time(hour=6, minute=30)),
    ("SEVEN_THIRTY_ONE", time(hour=7, minute=31)),
    ("EIGHT_FORTY_FOUR", time(hour=8, minute=44)),
    ("NINE_FORTY_FIVE", time(hour=9, minute=45)),
    ("TEN_FORTY_SIX", time(hour=10, minute=46)),
    ("ELEVEN_FIFTY_SEVEN", time(hour=11, minute=57)),
    ("TWELVE_EIGHTEEN", time(hour=12, minute=18)),
    ("TWELVE_FIFTY_NINE", time(hour=12, minute=59)),
    ("THIRTEEN_O_ONE", time(hour=13, minute=1)),
    ("SIXTEEN_FORTY", time(hour=16, minute=40)),
    ("SEVENTEEN_THIRTY_SEVEN", time(hour=17, minute=37)),
    ("EIGHTEEN_ELEVEN", time(hour=18, minute=11)),
    ("TWENTY_TWENTY_NINE", time(hour=20, minute=29)),
    ("TWENTY_TWO_TWENTY", time(hour=22, minute=20)),
    ("TWENTY_THREE_FIFTY_NINE", time(hour=23, minute=59)),
]

# Create a lookup dictionary for time objects by name
TIME_LOOKUP = {name: time_obj for name, time_obj in TIME_CONSTANTS}

# Helper function to create test cases from expected value mappings
def create_test_cases(expected_mappings):
    """Convert a dict of {time_obj: expected_value} to list of (name, time_obj, expected_value) tuples."""
    test_cases = []
    for name, time_obj in TIME_CONSTANTS:
        if time_obj in expected_mappings:
            test_cases.append((name, time_obj, expected_mappings[time_obj]))
    return test_cases

FEB_2 = datetime(2022, 2, 2, 22, 22, 22)
from unittest import TestCase

from default_commit_message import describe_day_of_week, describe_quarter_day, describe_quarter_hour, describe_half_hour, describe_hour


class TestTimeDescriptions(TestCase):
    def test_describe_day_of_week(self):
        expected_day_of_week = "Wednesday"
        actual = describe_day_of_week(FEB_2)
        self.assertEqual(expected_day_of_week, actual)


class TestQuarterHours(TestCase):
    def setUp(self):
        expected_quarter_hours = {
            TIME_LOOKUP["ZERO_HUNDRED_HOURS"]: "midnight",
            TIME_LOOKUP["ONE_O_CLOCK"]: "one o'clock",
            TIME_LOOKUP["ONE_TEN"]: "one o'clock",
            TIME_LOOKUP["TWO_O_CLOCK"]: "two o'clock",
            TIME_LOOKUP["TWO_FOURTEEN"]: "two o'clock",
            TIME_LOOKUP["THREE_FIFTEEN"]: "quarter past three",
            TIME_LOOKUP["FOUR_SIXTEEN"]: "quarter past four",
            TIME_LOOKUP["FIVE_TWENTY_NINE"]: "quarter past five",
            TIME_LOOKUP["SIX_THIRTY"]: "half past six",
            TIME_LOOKUP["SEVEN_THIRTY_ONE"]: "half past seven",
            TIME_LOOKUP["EIGHT_FORTY_FOUR"]: "half past eight",
            TIME_LOOKUP["NINE_FORTY_FIVE"]: "quarter to ten",
            TIME_LOOKUP["TEN_FORTY_SIX"]: "quarter to eleven",
            TIME_LOOKUP["ELEVEN_FIFTY_SEVEN"]: "quarter to noon",
            TIME_LOOKUP["TWELVE_EIGHTEEN"]: "quarter past noon",
            TIME_LOOKUP["TWELVE_FIFTY_NINE"]: "quarter to thirteen",
            TIME_LOOKUP["THIRTEEN_O_ONE"]: "thirteen o'clock",
            TIME_LOOKUP["TWENTY_THREE_FIFTY_NINE"]: "quarter to midnight",
        }
        self.quarter_hour_test_cases = create_test_cases(expected_quarter_hours)

    def test_quarter_hours(self):
        for name, time_obj, expected_description in self.quarter_hour_test_cases:
            with self.subTest(name=name):
                actual = describe_quarter_hour(time_obj)
                self.assertEqual(expected_description, actual)


class TestHalfHours(TestCase):
    def setUp(self):
        expected_half_hours = {
            TIME_LOOKUP["ZERO_HUNDRED_HOURS"]: "midnight",
            TIME_LOOKUP["ONE_O_CLOCK"]: "one o'clock",
            TIME_LOOKUP["ONE_TEN"]: "one o'clock",
            TIME_LOOKUP["TWO_O_CLOCK"]: "two o'clock",
            TIME_LOOKUP["TWO_FOURTEEN"]: "two o'clock",
            TIME_LOOKUP["THREE_FIFTEEN"]: "three o'clock",
            TIME_LOOKUP["FOUR_SIXTEEN"]: "four o'clock",
            TIME_LOOKUP["FIVE_TWENTY_NINE"]: "five o'clock",
            TIME_LOOKUP["SIX_THIRTY"]: "half past six",
            TIME_LOOKUP["SEVEN_THIRTY_ONE"]: "half past seven",
            TIME_LOOKUP["EIGHT_FORTY_FOUR"]: "half past eight",
            TIME_LOOKUP["NINE_FORTY_FIVE"]: "half past nine",
            TIME_LOOKUP["TEN_FORTY_SIX"]: "half past ten",
            TIME_LOOKUP["ELEVEN_FIFTY_SEVEN"]: "half past eleven",
            TIME_LOOKUP["TWELVE_EIGHTEEN"]: "noon",
            TIME_LOOKUP["TWELVE_FIFTY_NINE"]: "half past noon",
            TIME_LOOKUP["THIRTEEN_O_ONE"]: "thirteen o'clock",
            TIME_LOOKUP["TWENTY_THREE_FIFTY_NINE"]: "half past twenty-three",
        }
        self.half_hour_test_cases = create_test_cases(expected_half_hours)

    def test_half_hours(self):
        for name, time_obj, expected_description in self.half_hour_test_cases:
            with self.subTest(name=name):
                actual = describe_half_hour(time_obj)
                self.assertEqual(expected_description, actual)


class TestHourResolution(TestCase):
    def setUp(self):
        expected_hours = {
            TIME_LOOKUP["ZERO_HUNDRED_HOURS"]: "midnight",
            TIME_LOOKUP["ONE_O_CLOCK"]: "one o'clock",
            TIME_LOOKUP["ONE_TEN"]: "one o'clock",
            TIME_LOOKUP["TWO_O_CLOCK"]: "two o'clock",
            TIME_LOOKUP["TWO_FOURTEEN"]: "two o'clock",
            TIME_LOOKUP["THREE_FIFTEEN"]: "three o'clock",
            TIME_LOOKUP["FOUR_SIXTEEN"]: "four o'clock",
            TIME_LOOKUP["FIVE_TWENTY_NINE"]: "five o'clock",
            TIME_LOOKUP["SIX_THIRTY"]: "six o'clock",
            TIME_LOOKUP["SEVEN_THIRTY_ONE"]: "seven o'clock",
            TIME_LOOKUP["EIGHT_FORTY_FOUR"]: "eight o'clock",
            TIME_LOOKUP["NINE_FORTY_FIVE"]: "nine o'clock",
            TIME_LOOKUP["TEN_FORTY_SIX"]: "ten o'clock",
            TIME_LOOKUP["ELEVEN_FIFTY_SEVEN"]: "eleven o'clock",
            TIME_LOOKUP["TWELVE_EIGHTEEN"]: "noon",
            TIME_LOOKUP["TWELVE_FIFTY_NINE"]: "noon",
            TIME_LOOKUP["THIRTEEN_O_ONE"]: "thirteen o'clock",
            TIME_LOOKUP["TWENTY_THREE_FIFTY_NINE"]: "twenty-three o'clock"
        }
        self.hour_test_cases = create_test_cases(expected_hours)

    def test_hours(self):
        for name, time_obj, expected_description in self.hour_test_cases:
            with self.subTest(name=name):
                actual = describe_hour(time_obj)
                self.assertEqual(expected_description, actual)


class TestQuarterDayResolution(TestCase):
    def setUp(self):
        expected_quarter_day = {
            TIME_LOOKUP["ZERO_HUNDRED_HOURS"]: "night",        # 0:00
            TIME_LOOKUP["ONE_O_CLOCK"]: "night",               # 1:00
            TIME_LOOKUP["ONE_TEN"]: "night",                   # 1:10
            TIME_LOOKUP["TWO_O_CLOCK"]: "night",               # 2:00
            TIME_LOOKUP["TWO_FOURTEEN"]: "night",              # 2:14
            TIME_LOOKUP["THREE_FIFTEEN"]: "morning",           # 3:15
            TIME_LOOKUP["FOUR_SIXTEEN"]: "morning",            # 4:16
            TIME_LOOKUP["FIVE_TWENTY_NINE"]: "morning",        # 5:29
            TIME_LOOKUP["SIX_THIRTY"]: "morning",              # 6:30
            TIME_LOOKUP["SEVEN_THIRTY_ONE"]: "morning",        # 7:31
            TIME_LOOKUP["EIGHT_FORTY_FOUR"]: "morning",        # 8:44
            TIME_LOOKUP["NINE_FORTY_FIVE"]: "morning",         # 9:45
            TIME_LOOKUP["TEN_FORTY_SIX"]: "morning",           # 10:46
            TIME_LOOKUP["ELEVEN_FIFTY_SEVEN"]: "morning",      # 11:57
            TIME_LOOKUP["TWELVE_EIGHTEEN"]: "afternoon",       # 12:18
            TIME_LOOKUP["TWELVE_FIFTY_NINE"]: "afternoon",     # 12:59
            TIME_LOOKUP["THIRTEEN_O_ONE"]: "afternoon",        # 13:01
            TIME_LOOKUP["SIXTEEN_FORTY"]: "afternoon",         # 16:40
            TIME_LOOKUP["SEVENTEEN_THIRTY_SEVEN"]: "evening",  # 17:37
            TIME_LOOKUP["EIGHTEEN_ELEVEN"]: "evening",         # 18:11
            TIME_LOOKUP["TWENTY_TWENTY_NINE"]: "evening",      # 20:29
            TIME_LOOKUP["TWENTY_TWO_TWENTY"]: "night",         # 22:20
            TIME_LOOKUP["TWENTY_THREE_FIFTY_NINE"]: "night"    # 23:59
        }
        self.quarter_day_test_cases = create_test_cases(expected_quarter_day)

    def test_quarter_day(self):
        for name, time_obj, expected_description in self.quarter_day_test_cases:
            with self.subTest(name=name):
                actual = describe_quarter_day(time_obj)
                self.assertEqual(expected_description, actual)
