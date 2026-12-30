# My Habit tracking App
 A command line application to create, complete and analyse daily and weekly habits. It is written in Python and stores the data in a SQLite database (habits.db).

 # Requirments
 - Python 3.12
 - Packages listed in requirements.txt (fire)

 # Usage
 All commands have to be run in a terminal opened in the project folder.

 # Installation
 `pip install -r requirments.txt`

 # Start the program
  Start the program with `python cli.py` and follow the instructions on screen. The program shows the available commands and how to enter them.

 # Tests
 Type for predefined tests:
 `python -m unittest`

 Ensure all tests pass to verify the libary's functionallity on your system.

 # Project structure
| File | Function |
|---|---|
| `cli.py` | Command line interface |
| `habit.py` | Habit class |
| `database.py` | Saves and loads habits (SQLite) |
| `analytics.py` | Streak analysis and filtering |
| `fixtures.py` | Five example habits with test data |
| `test_project.py` | Unit tests |

 # Additional information
 Docstrings avaible for classes and methods in `PEP 8` and `Google Style` convention.
