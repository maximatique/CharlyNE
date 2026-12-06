"""Executable reference for the LIVE rules supplied to platform assistants."""
import unittest
from datetime import UTC, date, datetime
from zoneinfo import ZoneInfo

PARIS = ZoneInfo('Europe/Paris')


def event_status(start, end, now, status='confirmed'):
    if status == 'cancelled':
        return 'cancelled'
    if status != 'confirmed' or not start or not now or now.tzinfo is None:
        return 'unverified'

    def parse(value, is_end=False):
        if len(value) == 10:
            day = date.fromisoformat(value)
            return datetime.combine(day, datetime.max.time() if is_end else datetime.min.time(), PARIS)
        point = datetime.fromisoformat(value)
        if point.tzinfo:
            return point
        local = point.replace(tzinfo=PARIS)
        if local.utcoffset() != local.replace(fold=1).utcoffset():
            raise ValueError('Ambiguous or nonexistent local time')
        return local

    try:
        begins = parse(start)
        date_only_end = len(end or start) == 10
        ends = parse(end, is_end=True) if end else parse(start, is_end=True) if date_only_end else None
    except ValueError:
        return 'unverified'
    instant = now.astimezone(UTC)
    if ends is not None and ends.astimezone(UTC) < begins.astimezone(UTC):
        return 'unverified'
    if instant < begins.astimezone(UTC):
        return 'upcoming'
    if ends is not None:
        finish = ends.astimezone(UTC)
        return 'ongoing' if instant < finish or (date_only_end and instant == finish) else 'past'
    return 'past' if now.astimezone(begins.tzinfo).date() > begins.date() else 'end_unknown'


def consultation(states, native_web=True):
    """Report coverage among relevant active sources and the state of the agenda."""
    if not native_web:
        return [], 'unavailable', 'agenda_unverified'
    active = {key: result for key, (state, result) in states.items() if state == 'active'}
    usable = [key for key, result in active.items() if result in {'verified', 'verified_empty'}]
    coverage = 'unavailable' if not usable else 'partial' if len(usable) < len(active) else 'complete'
    agenda = {
        'verified': 'agenda_available',
        'verified_empty': 'no_upcoming_found',
    }.get(active.get('agenda'), 'agenda_unverified')
    return usable, coverage, agenda


class LivePolicyTests(unittest.TestCase):
    def test_date_only_and_inclusive_end(self):
        for start, end, instant, expected in [
            ('2026-12-07', None, '2026-12-06T22:59:59Z', 'upcoming'),
            ('2026-12-07', None, '2026-12-06T23:00:00Z', 'ongoing'),
            ('2026-12-07', None, '2026-12-07T23:00:00Z', 'past'),
            ('2026-12-06', '2026-12-08', '2026-12-08T22:59:59Z', 'ongoing'),
            ('2026-12-06', '2026-12-08', '2026-12-08T23:00:00Z', 'past'),
        ]:
            with self.subTest(start=start, instant=instant):
                self.assertEqual(event_status(start, end, datetime.fromisoformat(instant)), expected)

    def test_hours_and_timezones(self):
        for start, end, instant, expected in [
            ('2026-12-07T17:00:00Z', '2026-12-07T18:00:00Z', '2026-12-07T16:59:59Z', 'upcoming'),
            ('2026-12-07T17:00:00Z', '2026-12-07T18:00:00Z', '2026-12-07T17:00:00Z', 'ongoing'),
            ('2026-12-07T17:00:00Z', '2026-12-07T18:00:00Z', '2026-12-07T18:00:00Z', 'past'),
            ('2026-07-12T18:00:00', None, '2026-07-12T16:00:00Z', 'end_unknown'),
            ('2026-07-12T18:00:00', None, '2026-07-12T22:00:00Z', 'past'),
            ('2026-12-07T00:30:00+09:00', None, '2026-12-07T09:00:00+01:00', 'end_unknown'),
            ('2026-12-07T00:30:00+09:00', None, '2026-12-07T16:00:00+01:00', 'past'),
        ]:
            with self.subTest(start=start, instant=instant):
                self.assertEqual(event_status(start, end, datetime.fromisoformat(instant)), expected)

    def test_unconfirmed_events(self):
        now = datetime.fromisoformat('2026-12-06T18:00:00+01:00')
        for start, end, state, expected in [
            (None, None, 'confirmed', 'unverified'),
            ('lundi', None, 'confirmed', 'unverified'),
            ('2026-10-25T02:30:00', None, 'confirmed', 'unverified'),
            ('2027-03-28T02:30:00', None, 'confirmed', 'unverified'),
            ('2026-12-07', '2026-12-04', 'confirmed', 'unverified'),
            ('2026-12-07', None, 'cancelled', 'cancelled'),
            ('2026-12-07', None, 'postponed', 'unverified'),
        ]:
            with self.subTest(start=start, state=state):
                self.assertEqual(event_status(start, end, now, state), expected)
        self.assertEqual(event_status('2026-12-07', None, None), 'unverified')

    def test_no_web_and_standby(self):
        states = {'agenda': ('active', 'verified'), 'ics': ('standby', 'verified')}
        self.assertEqual(consultation(states, native_web=False), ([], 'unavailable', 'agenda_unverified'))
        self.assertEqual(consultation(states), (['agenda'], 'complete', 'agenda_available'))

    def test_partial_or_unavailable(self):
        for failure in ('403', '404', 'timeout', 'unreadable', 'ambiguous'):
            with self.subTest(failure=failure):
                states = {'agenda': ('active', failure), 'medias': ('active', 'verified'),
                          'ics': ('standby', 'verified')}
                self.assertEqual(consultation(states), (['medias'], 'partial', 'agenda_unverified'))
                del states['medias']
                self.assertEqual(consultation(states), ([], 'unavailable', 'agenda_unverified'))

    def test_verified_empty_is_not_an_outage(self):
        self.assertEqual(consultation({'agenda': ('active', 'verified_empty')}),
                         (['agenda'], 'complete', 'no_upcoming_found'))
