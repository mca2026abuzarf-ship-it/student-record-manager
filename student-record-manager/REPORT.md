# Mini Project Report: Console Record-Management Application

**Name:** YOUR NAME  **Roll No:** YOUR ROLL NO

## 1. Objective
To build a console application that combines core Python concepts to add, view, search, update and delete student records with permanent storage.

## 2. Design
Records are held in a dictionary keyed by roll number, which gives quick lookup and prevents duplicates. Each record is a dictionary with `roll_no` (int), `name` (str), `course` (str) and `marks` (float).

Flow: load file → show menu → run the chosen function → save after every change → repeat until Exit.

## 3. Functions
| Function | Purpose |
|---|---|
| load_records / save_records | Read and write the JSON file |
| get_text / get_roll_no / get_marks | Validate input |
| add_record, view_records, search_records, update_record, delete_record | Record operations |
| show | Print a table |
| main | Menu loop |

## 4. Concepts applied
- **Conditions and loops:** menu loop, repeated prompts until input is valid.
- **Exception handling:** `ValueError` for wrong numbers, `FileNotFoundError` on first run, `OSError` for save failures, `KeyboardInterrupt`/`EOFError` for forced exit.
- **File I/O:** data is written to a temporary file first, then replaces `students.json`. A damaged file is reported and not overwritten.

## 5. Testing
| Test | Expected result |
|---|---|
| Text as roll number | Asks again |
| Marks of 150 | Rejected |
| Add two records and view | Both listed |
| Search part of a name | Record found |
| Update marks only | Other fields unchanged |
| Delete and view | Record removed |
| Menu choice 9 | Invalid choice message |

## 6. Limitations and future scope
Single user only. Possible additions: sorting by marks, CSV export, a database such as SQLite.

## 7. Conclusion
The application meets the requirements using only the Python standard library.
