import sys
from datetime import datetime, time

import git

NAMED_HOURS = (0, 12, 24)

DAYS_OF_WEEK = [
  "Monday",
  "Tuesday",
  "Wednesday",
  "Thursday",
  "Friday",
  "Saturday",
  "Sunday"
]

DAY_PART_RESOLUTION = {
  "quarter_hour",
  "half_hour",
  "hour",
  "quarter_day",
  "day_night",
  "week_part"
}

HOUR_WORD = [
  'midnight',
  'one',
  'two',
  'three',
  'four',
  'five',
  'six',
  'seven',
  'eight',
  'nine',
  'ten',
  'eleven',
  'noon',
  'thirteen',
  'fourteen',
  'fifteen',
  'sixteen',
  'seventeen',
  'eighteen',
  'nineteen',
  'twenty',
  'twenty-one',
  'twenty-two',
  'twenty-three',
  'midnight'
]


def describe_quarter_hour(t: datetime | time):
    """Describes the time as being at the hour or quarter past."""
    if t.minute < 15:
        if t.hour in NAMED_HOURS:
            return HOUR_WORD[t.hour]
        return f"{HOUR_WORD[t.hour]} o'clock"
    elif t.minute < 30:
        return f"quarter past {HOUR_WORD[t.hour]}"
    elif t.minute < 45:
        return f"half past {HOUR_WORD[t.hour]}"
    elif t.minute < 60:
        return f"quarter to {HOUR_WORD[t.hour + 1 % len(HOUR_WORD)]}"

    return f"{HOUR_WORD[t.hour]} o'clock"


def describe_half_hour(t: datetime | time):
    """Describes the time as being on the hour or half past."""
    if t.minute >= 30:
        return f'half past {HOUR_WORD[t.hour]}'
    elif t.hour in NAMED_HOURS:
        return HOUR_WORD[t.hour]
    return f"{HOUR_WORD[t.hour]} o'clock"


def describe_hour(t: datetime | time):
    """Returns the name of the current hour."""
    if t.hour in NAMED_HOURS:
        return HOUR_WORD[t.hour]
    return f"{HOUR_WORD[t.hour]} o'clock"


def describe_quarter_day(t: datetime | time):
    """Describes the time as morning, afternoon, evening, or night."""
    if 3 <= t.hour <= 11:
        return "morning"
    elif 12 <= t.hour <= 16:
        return "afternoon"
    elif 17 <= t.hour <= 21:
        return "evening"
    else:  # 22-24 and 0-2
        return "night"


def describe_day_night(t: datetime | time):
    """Describes the time as daytime or nighttime."""
    if 6 < t.hour < 18:
        return "daytime"
    return "nighttime"


def describe_week_part(t: datetime):
    """Describes the day as being part of the weekend or work week."""
    if t.weekday() in [5, 6]:
        return "weekend"
    return "work week"


DAY_PART_DESCRIPTIONS = {
  "quarter_hour": describe_quarter_hour,
  "half_hour": describe_half_hour,
  "hour": describe_hour,
  "quarter_day": describe_quarter_day,
  "day_night": describe_day_night,
  "week_part": describe_week_part,
}


def describe_day_of_week(dt=None, tz=None):
    if dt is None:
        dt = datetime.now(tz)

    return DAYS_OF_WEEK[dt.weekday()]


def describe_part_of_day(resolution, dt=None, tz=None):
    if dt is None:
        dt = datetime.now(tz)

    return DAY_PART_DESCRIPTIONS[resolution](dt)


def main(note='notes'):
    repo = git.Repo('.')
    repo.git.add(A=True)
    now = datetime.now()

    commit_message = f"{now.strftime('%Y%m%d-%H%M%S')} - {note}"
    if repo.is_dirty(index=True, working_tree=True, untracked_files=True):
        repo.index.commit(commit_message)
        print(f'committed: {commit_message}')
    else:
        print('No changes to commit')

if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else 'notes')
