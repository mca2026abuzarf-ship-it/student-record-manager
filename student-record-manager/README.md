# Student Record Management System

## Description
A menu-driven Python console application that manages student records and saves them in a JSON file.

## Features
- Add, view, search, update and delete records
- Input validation and unique roll numbers
- Data is kept after the program closes

## Concepts used
Python 3 (standard library only): data types and variables, dictionaries and lists, conditions and loops, functions, exception handling, File I/O (JSON), menu-driven design.

## How to run
```
python main.py
```

## Files
- `main.py`: source code
- `students.json`: data file
- `REPORT.md`: assignment report
- `screenshots/`: screenshots of the running application

## Screenshots
![Add record](screenshots/add.png)
![View records](screenshots/view.png)
![Search and update](screenshots/search_update.png)
![Delete](screenshots/delete.png)

## Sample input/output
```

===== Student Record Manager =====
1. Add
2. View all
3. Search
4. Update
5. Delete
6. Exit
Enter choice (1-6): 1
Roll number: abc
Please enter a whole number.
Roll number: 101
Name: Asha Patil
Course: BSc IT
Marks (0-100): 150
Marks must be between 0 and 100.
Marks (0-100): 88
Record added successfully.

===== Student Record Manager =====
1. Add
2. View all
3. Search
4. Update
5. Delete
6. Exit
Enter choice (1-6): 1
Roll number: 102
Name: Rahul Shah
Course: BCA
Marks (0-100): 76
Record added successfully.

===== Student Record Manager =====
1. Add
2. View all
3. Search
4. Update
5. Delete
6. Exit
Enter choice (1-6): 2

Roll    Name                  Course          Marks
---------------------------------------------------
101     Asha Patil            BSc IT           88.0
102     Rahul Shah            BCA              76.0

===== Student Record Manager =====
1. Add
2. View all
3. Search
4. Update
5. Delete
6. Exit
Enter choice (1-6): 3
Enter roll number or name: asha

Roll    Name                  Course          Marks
---------------------------------------------------
101     Asha Patil            BSc IT           88.0

===== Student Record Manager =====
1. Add
2. View all
3. Search
4. Update
5. Delete
6. Exit
Enter choice (1-6): 4
Roll number: 102
Press Enter to keep the current value.
Name [Rahul Shah]: 
Course [BCA]: 
Marks [76.0]: 81
Record updated successfully.

===== Student Record Manager =====
1. Add
2. View all
3. Search
4. Update
5. Delete
6. Exit
Enter choice (1-6): 5
Roll number: 101
Are you sure? (y/n): y
Record deleted successfully.

===== Student Record Manager =====
1. Add
2. View all
3. Search
4. Update
5. Delete
6. Exit
Enter choice (1-6): 2

Roll    Name                  Course          Marks
---------------------------------------------------
102     Rahul Shah            BCA              81.0

===== Student Record Manager =====
1. Add
2. View all
3. Search
4. Update
5. Delete
6. Exit
Enter choice (1-6): 9
Invalid choice. Try again.

===== Student Record Manager =====
1. Add
2. View all
3. Search
4. Update
5. Delete
6. Exit
Enter choice (1-6): 6
Goodbye!
```

## GitHub repository
Author: YOUR NAME (Roll No: YOUR ROLL NO)
Link: https://github.com/YOUR-USERNAME/student-record-manager
