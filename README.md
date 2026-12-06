# Campus Compass

A text-based Python program that helps Angelo State University students
find campus resources quickly: study help, food, health, careers,
tech support, recreation, and emergency contacts.

CS 1314 Personal Project, Part 2
Author: Tabitha Ondieki

## Files needed to run
- `main.py` (the program)
- `resources.py` (the starter resource data)
Both files must be in the same folder.

## How to run
1. Install Python 3.
2. Put `main.py` and `resources.py` in the same folder.
3. Open a terminal in that folder.
4. Run: `python main.py` (on some computers: `python3 main.py`)

No extra packages are needed. The program creates two small files by
itself the first time you use them: `favorites.txt` and
`custom_resources.txt`. If they do not exist, the program starts fresh.

## Menu
1. Emergency contacts and help
2. Browse all campus resources
3. Find resources by category
4. Search resources by keyword (one or more words)
5. View my favorite resources (save and remove)
6. Add my own resource
7. Exit

## Python concepts used
- Part 1: variables, input/output, f-strings, while loop, if/elif/else,
  for loops, user-defined functions, lists of dictionaries
- File I/O: favorites and added resources are saved to text files and
  loaded when the program starts
- Exception handling: try/except for non-number input, a missing file,
  file errors, and damaged lines in a saved file
- Input validation: `get_number()` keeps asking until a valid number is
  entered; blank names are rejected; phone numbers are checked
- String manipulation: strip, lower, replace, split, join
- Regular expressions: phone numbers must match 325-942-2371, and extra
  spaces are collapsed with `re.sub`

## Important note
The resource information is starter data entered by hand. Hours and
contact details can change, so please confirm with each office. In an
emergency, call 911.

## Ideas for the future
- "Open now" feature that reads the hours
- Pulling hours automatically from official pages
- A web or phone version