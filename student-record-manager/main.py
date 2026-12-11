"""Student Record Management System (console application)."""
import json
import os

DATA_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "students.json")


# ---------- File I/O ----------
def load_records():
    """Return records as a dictionary {roll_no: record}."""
    try:
        with open(DATA_FILE, "r", encoding="utf-8") as file:
            data = json.load(file)
        return {int(r["roll_no"]): {"roll_no": int(r["roll_no"]), "name": str(r["name"]),
                "course": str(r["course"]), "marks": float(r["marks"])} for r in data}
    except FileNotFoundError:
        return {}  # first run: no file yet


def save_records(records):
    """Save all records. Return True on success."""
    temp_file = DATA_FILE + ".tmp"
    try:
        with open(temp_file, "w", encoding="utf-8") as file:
            json.dump(list(records.values()), file, indent=4)
        os.replace(temp_file, DATA_FILE)  # old file stays safe if writing fails
        return True
    except OSError as error:
        print(f"Error: could not save data ({error}).")
        return False


# ---------- Input validation ----------
def get_text(prompt, current=None):
    """Ask for non-empty text. When updating, Enter keeps the current value."""
    while True:
        value = input(prompt).strip()
        if value:
            return value
        if current is not None:
            return current
        print("This field cannot be empty.")


def get_roll_no():
    while True:
        try:
            roll_no = int(input("Roll number: "))
            if roll_no > 0:
                return roll_no
            print("Roll number must be positive.")
        except ValueError:
            print("Please enter a whole number.")


def get_marks(prompt, current=None):
    while True:
        value = input(prompt).strip()
        if not value and current is not None:
            return current
        try:
            marks = float(value)
            if 0 <= marks <= 100:
                return marks
            print("Marks must be between 0 and 100.")
        except ValueError:
            print("Please enter a number.")


# ---------- Record operations ----------
def show(records_list):
    print(f"\n{'Roll':<8}{'Name':<22}{'Course':<15}{'Marks':>6}")
    print("-" * 51)
    for r in records_list:
        print(f"{r['roll_no']:<8}{r['name']:<22}{r['course']:<15}{r['marks']:>6.1f}")


def add_record(records):
    roll_no = get_roll_no()
    if roll_no in records:
        print("A record with this roll number already exists.")
        return
    record = {"roll_no": roll_no, "name": get_text("Name: "),
              "course": get_text("Course: "), "marks": get_marks("Marks (0-100): ")}
    records[roll_no] = record
    if save_records(records):
        print("Record added successfully.")
    else:
        del records[roll_no]


def view_records(records):
    if not records:
        print("No records found.")
        return
    show([records[key] for key in sorted(records)])


def search_records(records):
    keyword = get_text("Enter roll number or name: ").lower()
    matches = [r for r in records.values()
               if keyword == str(r["roll_no"]) or keyword in r["name"].lower()]
    if matches:
        show(matches)
    else:
        print("No matching record.")


def update_record(records):
    roll_no = get_roll_no()
    if roll_no not in records:
        print("Record not found.")
        return
    old = records[roll_no]
    print("Press Enter to keep the current value.")
    records[roll_no] = {
        "roll_no": roll_no,
        "name": get_text(f"Name [{old['name']}]: ", old["name"]),
        "course": get_text(f"Course [{old['course']}]: ", old["course"]),
        "marks": get_marks(f"Marks [{old['marks']}]: ", old["marks"]),
    }
    if save_records(records):
        print("Record updated successfully.")
    else:
        records[roll_no] = old


def delete_record(records):
    roll_no = get_roll_no()
    if roll_no not in records:
        print("Record not found.")
        return
    if input("Are you sure? (y/n): ").strip().lower() != "y":
        print("Delete cancelled.")
        return
    old = records.pop(roll_no)
    if save_records(records):
        print("Record deleted successfully.")
    else:
        records[roll_no] = old


# ---------- Menu ----------
def main():
    try:
        records = load_records()
    except (OSError, ValueError, KeyError, TypeError) as error:
        # Stop here so a damaged file is never overwritten
        print(f"Cannot read {DATA_FILE}: {error}")
        return

    actions = {"1": add_record, "2": view_records, "3": search_records,
               "4": update_record, "5": delete_record}
    try:
        while True:
            print("\n===== Student Record Manager =====")
            print("1. Add\n2. View all\n3. Search\n4. Update\n5. Delete\n6. Exit")
            choice = input("Enter choice (1-6): ").strip()
            if choice == "6":
                break
            if choice in actions:
                actions[choice](records)
            else:
                print("Invalid choice. Try again.")
    except (KeyboardInterrupt, EOFError):
        print()
    print("Goodbye!")


if __name__ == "__main__":
    main()
