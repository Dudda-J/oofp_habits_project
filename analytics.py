"""Analyze habits and their completions.

Contains functional analytics, such as filtering habits by periodicity
and calculating streaks.

All habit objects are passed via CLI.
"""
from habit import Periodicity

def get_current_habits(habits):
    """Return all curently tasked habits.

    Args:
        habits (list[Habit]): List of Habit ojects.
    
    Returns:
        tuple: List determined habit names.
    """
    names = []
    for habit in habits:
        names.append(habit.get_name())
    return tuple(names)


def same_period(habits, period):
    """Return all habits with same period.

    Args:
        habits (list[Habit]): List of Habit ojects.
        period (Periodicity): Periodicity to look for. Either "daily" or "weekly" as enum.
    
    Returns:
        tuple: List of determined streaks.
    """
    same_period_habits = []  
    for habit in habits:
        if habit.get_periodicity().value == period.value:
            same_period_habits.append(habit.get_name())
    return tuple(same_period_habits)


def _streaks(habit):
    """Determining all Streaks for one given habit - Internal function.
    
    Args:
        habit (Habit): Habit object.
    
    Returns:
        list: All calculated streaks or empty list (return just for internal usage).
    """
    period = habit.get_periodicity().value
    completions = habit.get_completions()
    if not completions:
        return []

    numbers = []

    for ts in completions:
        day = ts.date().toordinal() # Converts a date into single number.
        if period == Periodicity.daily.value:
            numbers.append(day)
        else:
            numbers.append((day - 1) // 7) # Converts a sequential day number into a week number.

    numbers = sorted(set(numbers)) # Count each period only once and sort them in ascending order.
    streaks = []
    current = 1 # Streak starts at day one (first completion).
    
    for i in range(1, len(numbers)):
        if numbers[i] - numbers[i-1] == 1:
            current +=1
        else:
            streaks.append(current)
            current = 1
    streaks.append(current)
    return streaks


def longest_streak(habits):
    """Determine habit with longest streak.
    
    Args:
        habits (list[Habit]): List of Habit ojects.
    
    Returns:
        tuple: Habit name and streak of habit with longest streak.
    """
    all_habits_streaks = []
    for habit in habits:
        all_habits_streaks.append((max(_streaks(habit), default=0), habit.get_name())) # Saves the maximum streak for each habit.

    longest_streak = max(all_habits_streaks, default=(0, None))
    return longest_streak


def habits_longest_streak(habits, habit):
    """Calculate longest streak for given habit.
    
    Args:
        habits (list[Habit]): List of Habit ojects.
        habit (Habit): String of requested object.
    
    Returns:
        int: Streak value.
    """
    max_streak = 0
    for h in habits:
        if h.get_name() == habit:
            max_streak = max(_streaks(h), default=0)
            return max_streak