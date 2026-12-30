"""Command line interface of the habit tracker.

Provides commands to create, complete and delete habits and to
show analytics, using the Fire library.
"""
import fire
import analytics
from database import Database
from habit import Habit, Periodicity
from datetime import datetime
import shlex
from fixtures import create_fixture_habits

#Internal method
def _get_db():
    """Return a Database object connected to habits.db.

    Returns:
        A Database file is created if it does not exist yet. Otherwise, a reference is made to the existing object.
    """
    return Database("habits.db")


def list_habits():
    """Lists all saved habits from the database, with following infos in that order for each habit object:
    - Name
    - Periodicity
    - List of completions
    """
    habits = _get_db().list_habits()
    if not habits:
        print("No habits saved.")
        return
    else:
        print(len(habits), "Habits found:")
        for habit in habits:
            print(habit.get_name(),"-", habit.get_periodicity().value, "; ".join(t.strftime("%H:%M-%d.%m.%Y") for t in habit.get_completions()))


def add(name, period):
    """Create new Habit object and saves to the database.

    Args:
        name (str): Name of the new habit.
        periodicity (str): Either "daily" or "weekly".
    """
    try:
        period = Periodicity(period.lower()) # No case-sensitivity for periodicity input.
    except ValueError:
        valids = ", ".join(p.value for p in Periodicity)
        print("Invalid periodicity entered. Use one of:", valids)
        return
    
    dbf = _get_db() # dbf is database file.
    for i in dbf.list_habits():
        if i.get_name() == name:
            print("A habit with this name already exists.")
            return
    
    habit = Habit(name, period)
    dbf.save_habit(habit)
    print("Habit was created successfully.")


def complete(name):
    """Saves a completion for a habit at the current time.

    Args:
        name (str): Name of habit.     
    """
    dbf = _get_db()
    timestamp_now = datetime.now() # Use same timestamp for the habit object completion and the database.
    for habit in dbf.list_habits():
        if habit.get_name() == name:
            habit.complete(timestamp_now)
            dbf.save_completion(habit, timestamp_now)
            print("Habit was completed successfully.")
            return
    print("No habit found to complete")


def delete(name):
    """Delete the called habit.

    Args:
        name (str): Name of habit.     
    """
    if _get_db().delete_habit(name):
        print("Habit has been deleted.")
    else:
        print("Habit could not be found.")


def current_habits():
    """Lists all currently tracked habits."""
    names = analytics.get_current_habits(_get_db().list_habits())
    if not names:
        print("No currently tracked habits found.")
    else:
        print("Currently tracked habits:")
        for name in names:
            print(name)


def same_period(period):
    """List all habits with the given periodicity.

    Args:
        period (str): Either "daily" or "weekly".
    """
    period = Periodicity(period.lower())
    sames = analytics.same_period(_get_db().list_habits(), period)
    if not sames:
        print("No habits with given periodicity found.")
    else:
        print("All habits with given periodicity:")
        for habit in sames:
            print(habit)


def longest_streak():
    """Print the Habit with the longest streak."""
    max_streak, name = analytics.longest_streak(_get_db().list_habits())
    print("Habit with longest streak is", name, "with streak of", max_streak)


def habits_streak(habit):
    """Print the longest streak for given habit.

    Args:
        habit (Habit): Habit object for which the longest streak is to be detected.
    """
    result = analytics.habits_longest_streak(_get_db().list_habits(), habit)
    if result == 0:
        print("No streaks fulfilled for this habit.")
    elif result == None:
        print("No habit found.")
    else:
        print("The longest streak is", result)


def load_examples():
    """Saves the predefined example habits (test-fixtures) and their completions to the database,
       to ensure complex usage of the app."""
    dbf = _get_db()
    existing = [habit.get_name() for habit in dbf.list_habits()]

    for habit in create_fixture_habits():
        if habit.get_name() in existing:
            print("Habit ", habit.get_name(), " already exists.")
            continue
        dbf.save_habit(habit)
        for timestamp in habit.get_completions():
            dbf.save_completion(habit, timestamp)
        print(habit.get_name(), "loaded successfully.")
    return


def delete_all():
    """Delete all saved habits from database."""
    if not _get_db().list_habits():
        print("No habits saved, nothing to delete.")
        return
    
    for habit in _get_db().list_habits():
        _get_db().delete_habit(habit.get_name())

    print("Habits are deleted. Database is empty.")


if __name__ == "__main__":
    commands = {
        "list": list_habits,
        "add":  add,
        "complete": complete,
        "delete": delete,
        "current": current_habits,
        "same": same_period,
        "longest": longest_streak,
        "streak": habits_streak,
        "examples": load_examples,
        "delete-all": delete_all
    }


    #Explanations in the terminal
    hints = {
        "add": "[name (continuous)] [daily/weekly]",
        "complete": "[name]",
        "delete": "[name]",
        "same": "[daily/weekly]",
        "streak": "[name]"
    }
    print("Welcome to your habit tracker!\nAvaible commands are listed below. " \
          "Chose command and complete as shown, using own input.")
    for comm in commands:
        print(comm, hints.get(comm, ''))
    print("Type “exit” to exit the program.")


    while True:
        user_input = input("> ").strip()

        if user_input == "exit":
            break
        if not user_input:
            continue

        try:
            fire.Fire(commands, command=shlex.split(user_input))
        except SystemExit:
            pass # Fire-error does not exit program
        except Exception as error:
            print("Error:", error)