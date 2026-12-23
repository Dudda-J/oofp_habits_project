"""Habit class and periodicity enum of the habit tracker."""
from enum import Enum
from datetime import datetime



class Periodicity(Enum):
    """Define how often a habit has to be completed as allowed inputs."""
    daily = "daily"
    weekly = "weekly"


class Habit:
    """Represent a habit that can be tracked."""
    def __init__(self, name, periodicity, created: datetime = None, completions: list = None):
        """Create a new habit.

        Args:
            name (str): Name of the habit (as string).
            periodicity (Periodicity): Either "daily" or "weekly" (as enum).
            created (datetime): Date and time at creation of habit (as datetime).
            completions (list): List of completions for one habit object (as list).
        """
        # Attributes
        self._name = name
        self._periodicity = periodicity
        self._created = created if created is not None else datetime.now()
        self._completions = completions if completions is not None else []


    def get_name(self):
        """Return the name of the habit.

        Returns:
            str: Name of the habit.
        """
        return self._name


    def get_periodicity(self):
        """Return the periodicity of the habit.

        Returns:
            Periodicity: Periodicity of the habit. Possible is "daily" or "weekly" defined as enum.
        """
        return self._periodicity


    def get_created(self):
        """Return the created timestamp object of the habit.
        
        Returns:
            datetime: Date and time at which the habit was created.
        """
        return self._created


    def get_completions(self):
        """Return all completions of the habit.

        Returns:
        list[datetime]: Times of all completions, empty list if there are none.
        """
        return tuple(self._completions)


    def complete(self, timestamp=None):
        """Mark the habit as completed.

        Args:
            timestamp (datetime / None): Time of the completion as a datetime object.
                Defaults to the current time. Passing a value allows
                tests to use specific points in time.
        """
        if timestamp is None:
            timestamp = datetime.now()
        self._completions.append(timestamp)