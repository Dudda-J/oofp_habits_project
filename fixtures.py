"""Creating fixtures for 5 habits over 4 weeks, for testing purposes."""
from datetime import datetime, timedelta
from habit import Habit, Periodicity

start = datetime(2026, 11, 18, 9, 0)

def create_fixture_habits():
    """Create five predefined habits with four weeks of example data.
       The habits serve as test fixture and as predefined data for the app.
       Completions use fixed dates starting at START, so results are reproducible.

    Returns:
        list[Habit]: The five habits, each with its completions.
    """
    sport = Habit("sport", Periodicity.weekly, created = start)
    for week in range(4): # Case: No interruptions in weekly habit, ONE streak with max. value (Streak=4)
        sport.complete(start + timedelta(weeks=week , days=1)) # Completes every week on Thursday


    teeth = Habit("teeth brushing", Periodicity.daily, created = start)
    for day in range(28): # Case: No interruptions in daily habit, ONE streak with max. value (Streak=28)
        teeth.complete(start + timedelta(days=day)) # Completes every day


    cleaning = Habit("cleaning", Periodicity.daily, created = start)
    for day in range(28):
        if day == 8:
            continue
        cleaning.complete(start + timedelta(days=day))


    groceries = Habit("groceries", Periodicity.weekly, created = start)
    for week in range(4):
        if week == 1:
            continue
        groceries.complete(start + timedelta(weeks=week, days=3)) # Completes on Saturday


    # Wild Habit, erstmal 3 Wochen abwechselnd, und die letzte Woche ganz wild, mit Mitternahtsüberlauf, mehrere abhackungen am tag, etc. ..
    # Sollte ich mir das einmal als Liste ausgeben lassen, um die Zeitpunkte zu prüfen?
    vacuum = Habit("vacuum", Periodicity.daily, created = start)
    for day in range(0, 21, 2):
        vacuum.complete(start + timedelta(days=day)) # First 3 weeks with alternating completing and skipping
    
    vacuum.complete(start + timedelta(days=21, hours=8))
    vacuum.complete(start + timedelta(days=21, hours=23, minutes=59)) # 23:59, test for crossing midnight
    vacuum.complete(start + timedelta(days=22, minutes=1))            # 00:01 Folgetag
    vacuum.complete(start + timedelta(days=24, hours=9))
    vacuum.complete(start + timedelta(days=24, hours=11))
    vacuum.complete(start + timedelta(days=24, hours=16))
    vacuum.complete(start + timedelta(days=24, hours=18))
    vacuum.complete(start + timedelta(days=24, hours=21))             # 3x am selben Tag


    return [sport, teeth, cleaning, groceries, vacuum]
