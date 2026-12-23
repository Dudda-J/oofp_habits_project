"""Database access of the habit tracker."""
from datetime import datetime
from habit import Habit
from habit import Periodicity
import sqlite3



class Database:
    """Store and load habits and their completions in a SQLite database.

    The data is kept in two tables: habits and completions.
    Each completion is linked to its habit via the habit name.
    """


    def __init__(self, filename):
        """Create a new database.

        Args:
            filename (str): Name of database file
        """
        #Attribut
        self._filename = filename

        
        self.database_file = sqlite3.connect(filename)
        self.database_file.execute("PRAGMA foreign_keys = ON")
        self.create_tables()



    def _create_tables(self):
        """Create the tables 'habits' and 'completions' if they do not exist."""
        cursor = self.database_file.cursor()
        cursor.execute("""CREATE TABLE IF NOT EXISTS habits (
        name        TEXT        PRIMARY KEY,
        periodicity TEXT        NOT NULL,
        created     DATETIME    NOT NULL
        )""")

        cursor.execute("""CREATE TABLE IF NOT EXISTS completions (
        habit_name  TEXT     NOT NULL,
        timestamp   DATETIME    NOT NULL,
        FOREIGN KEY (habit_name)  REFERENCES habits(name)
        )""")

        self.database_file.commit()


    
    def save_habit(self, habit):
        """Save a habit into the database.

        Args:
            habit (Habit): Habit object which should be saved.
        """
        cursor = self.database_file.cursor()
        cursor.execute(
            "INSERT INTO habits (name, periodicity, created) VALUES (?, ?, ?)",
            (
            habit.get_name(),
            habit.get_periodicity().value,
            habit.get_created().isoformat()
            ))
        self.database_file.commit()
        habit.id = cursor.lastrowid # Id is automatically stored internally.



    def save_completion(self, habit, timestamp):
        """Print the longest streak for given habit.

        Args:
            habit (Habit): Habit for which the completion should be saved.
            timestamp (datetime): Date and time in isoformat of completion.
        """
        cursor = self.database_file.cursor()
        cursor.execute(
            "INSERT INTO completions VALUES (?, ?)",
            (
            habit.get_name(),
            timestamp.isoformat()
            ))
        self.database_file.commit()



    def delete_habit(self, name) -> bool:
        """Delete a habit and all its completions from the database.

        Args:
            name (str): Name of the habit to delete.

        Returns:
            bool: True ('1') if the habit was deleted, False ('0') if no habit with this name exists.
        """
        self.database_file.execute("DELETE FROM completions WHERE habit_name = ?", (name,))
        cursor = self.database_file.execute("DELETE FROM habits WHERE name = ?", (name,))
        self.database_file.commit()
        return cursor.rowcount > 0 # Rowcount is the number of deleted rows (0 means nothing was found).



    #Test method for CLI display
    def list_habits(self):
        """Load all habits stored in the database (temporaryinternal test method).

        Returns:
            list[Habit]: All saved habits, empty list if no habits are saved.
        """
        habits = []
        rows = self.database_file.execute(
            "SELECT name, periodicity, created FROM habits").fetchall()
        for habit_name, periodicity, created in rows:
            times = self.database_file.execute(
                "SELECT timestamp FROM completions WHERE habit_name = ? ORDER BY timestamp",
                (habit_name,)).fetchall()
            habit=Habit(habit_name, Periodicity(periodicity),
                        datetime.fromisoformat(created),
                        [datetime.fromisoformat(t) for (t,) in times])
            habits.append(habit)
        return habits