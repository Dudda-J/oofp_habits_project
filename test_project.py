"""Unit tests for the habit tracker.

Covers the Habit class and the analytics module, using the predefined
habits from fixtures.py as test fixtures. Run from the project folder with:
    python -m unittest
"""
from habit import Habit, Periodicity
import analytics
import unittest
from fixtures import create_fixture_habits
from datetime import datetime

class Test(unittest.TestCase):
    """Test cases for the Habit class and the analytics functions.

    Each test starts with fresh fixture habits created in setUp.
    """
    def setUp(self):
        self.habits_fixtures = create_fixture_habits() # Used for analytics-tests


    #Ab hier Habits tests ------------------------------------------------------------------------
    def test_habit_complete(self): # test_habit_complete_adds_completion
        """Checks whether a new habit is created with empty completions, and whether adding completions works successfully"""
        habit = Habit("Test Habit", Periodicity.daily)
        start_len = len(habit.get_completions())
        habit.complete(datetime(2026, 11, 11, 11, 11))
        comp_len = len(habit.get_completions())
        self.assertEqual(1, comp_len - start_len)


    def test_habit_created(self):
        """created is set to the current time when a habit is made. Case: Checks whether the current time is stored in 'habit'."""
        before_test = datetime.now()
        habit = Habit("Test Habit", Periodicity.daily)
        after_test = datetime.now()
        self.assertTrue(before_test <= habit.get_created() <= after_test)


    def test_habit_complete_multiple_times(self):
        """Several completions are all kept, in the order they were added."""
        habit = Habit("Test Habit", Periodicity.daily)
        day1 = datetime(2026, 11, 2, 8, 0)
        day2 = datetime(2026, 11, 3, 8, 30)
        day3 = datetime(2026, 11, 4, 9, 0)
        for day in (day1, day2, day3):
            habit.complete(day)
        self.assertEqual((day1, day2, day3), habit.get_completions())


    def test_habit_complete_same_period_twice(self):
        """Two completions on the same day are both stored."""
        habit = Habit("Test Habit", Periodicity.daily)
        habit.complete(datetime(2026, 11, 2, 8, 0))
        habit.complete(datetime(2026, 11, 2, 20, 0))
        self.assertEqual(2, len(habit.get_completions()))


    # Ab hier Analytics tests --------------------------------------------------------------------
    
    def test_weekly_max_streak(self):
        """Checks the streak calculation for a habit using a simple completion list (daily & weekly)."""
        self.assertEqual(4, analytics.habits_longest_streak(self.habits_fixtures, "sport"))
        self.assertEqual(28, analytics.habits_longest_streak(self.habits_fixtures, "teeth brushing")) # First value is expected '3', second value is determined
    

    def test_analytics_current_habits(self):
        """current_habits returns all habits of the given list. Expected: 5"""
        result = analytics.get_current_habits(self.habits_fixtures)
        self.assertEqual(len(self.habits_fixtures), len(result))


    def test_analytics_current_habits_empty_list(self): # Evtl. Löschen
        """current_habits returns an empty result for an empty list."""
        result = analytics.get_current_habits([])
        self.assertEqual(0, len(result))


    def test_analytics_same_period_daily(self):
        """same_period returns only the daily habits of the list. Checks whether the filter is correctly applied by period."""
        dailys = analytics.same_period(self.habits_fixtures, Periodicity.daily)
        self.assertEqual(("teeth brushing", "cleaning", "vacuum"), dailys) # Hier die in Fixtures eingetragenen Dailys eintragen


    def test_analytics_same_period_weekly(self):
        """same_period returns only the weekly habits of the list. Checks whether the filter is correctly applied by period."""
        weeklys = analytics.same_period(self.habits_fixtures, Periodicity.weekly)
        self.assertEqual(("sport", "groceries"), weeklys)


    def test_analytics_habits_longest_streak_daily_with_gap(self):
        """The longest of daily streaks is returned. Habit 'cleaning' represents test, with 2 streaks of 7 and 19."""
        self.assertEqual(19, analytics.habits_longest_streak(self.habits_fixtures, "cleaning"))


    def test_analytics_habits_longest_streak_weekly_with_gap(self):
        """The longest of two weekly streaks is returned. Habit 'groceries' represents test, with 2 streaks of 1 and 2."""                            
        self.assertEqual(2, analytics.habits_longest_streak(self.habits_fixtures, "groceries"))


    def test_analytics_habits_longest_streak_no_completions(self):
        """A hait without completions has a streak of 0. Test of a local and empty habit object."""
        test_habit = Habit("Empty", Periodicity.daily)
        test_list = [test_habit]
        self.assertEqual(0, analytics.habits_longest_streak(test_list, "Empty"))


    def test_analytics_longest_streak_all_habits(self):
        """The habit with the longest streak of all habits is found."""
        streak, name = analytics.longest_streak(self.habits_fixtures)
        self.assertEqual("teeth brushing", name)
        self.assertEqual(28, streak)


    def test_analytics_longest_streak_empty_list(self):
        """An empty habit list returns no name and a streak of 0."""
        streak,name = analytics.longest_streak([])
        self.assertEqual(0, streak)
        self.assertIsNone(name)


    # EIGENE TESTFÄLLE DER TESTGEDANKEN IN DEN FIXTURES ABFRAGEN:
    def test_analytics_several_completions_one_streak_count(self):
        """Several completions on the same day are stored, but count as one streak increment."""
        self.assertEqual(3, analytics.habits_longest_streak(self.habits_fixtures, "vacuum"))