import json
import os
from datetime import datetime

DB_FILE = "students.json"

# ---------- DATA LAYER ----------
def load_students():
    """Load students from JSON file. Return dict. Create file if missing."""
    if not os.path.exists(DB_FILE):
        with open(DB_FILE, "w") as f:
            json.dump({}, f)
        return {}
    try:
        with open(DB_FILE, "r") as f:
            return json.load(f)
    except json.JSONDecodeError:
        print("Warning: Database corrupted. Starting fresh.")
        return {}

def save_students(students):
    """Save students dict to JSON file."""
    with open(DB_FILE, "w") as f:
        json.dump(students, f, indent=4)

# ---------- VALIDATION ----------
def get_int_input(prompt, min_val=None, max_val=None):
    """Force integer input. Keep asking until valid."""
    while True:
        try:
            val = int(input(prompt))
            if min_val is not None and val < min_val:
                print(f"Value must be >= {min_val}")
                continue
            if max_val is not None and val > max_val:
                print(f"Value must be <= {max_val}")
                continue
            return val
        except ValueError:
            print("Invalid input. Enter a number.")

def get_float_input(prompt, min_val=None, max_val=None):
    """Force float input."""
    while True:
        try:
            val = float(input(prompt))
            if min_val is not None and val < min_val:
                print(f"Value must be >= {min_val}")
                continue
            if max_val is not None and val > max_val:
                print(f"Value must be <= {max_val}")
                continue
            return val
        except ValueError:
            print("Invalid input. Enter a number.")

# ---------- CORE FUNCTIONS ----------
def add_student(students):
    """Add new student. ID must be unique."""
    print("\n--- Add Student ---")
    student_id = input("Enter Student ID [LKW001]: ").strip().upper()

    if not student_id:
        print("ID cannot be empty.")
        return

    if student_id in students:
        print("Error: Student ID already exists.")
        return

    name = input("Enter Full Name: ").strip()
    if not name:
        print("Name cannot be empty.")
        return

    age = get_int_input("Enter Age: ", 16, 60)
    dept = input("Enter Department [IT, Business, Engineering]: ").strip().upper()
    attendance = get_float_input("Enter Attendance %: ", 0, 100)

    students[student_id] = {
        "name": name,
        "age": age,
        "department": dept,
        "attendance": attendance,
        "gpa": 0.0,
        "date_added": datetime.now().strftime("%Y-%m-%d")
    }

    save_students(students)
    print(f"Student {name} added successfully.")

def view_all_students(students):
    """Display all students in table format."""
    if not students:
        print("\nNo students found.")
        return

    print("\n{:<10} {:<20} {:<12} {:<12} {:<10} {:<6}".format(
        "ID", "Name", "Dept", "Attendance", "GPA", "Status"))
    print("-" * 75)

    for sid, data in students.items():
        status = "Eligible" if data["attendance"] >= 80 else "Barred"
        print("{:<10} {:<20} {:<12} {:<12.1f}% {:<6.2f} {:<6}".format(
            sid, data["name"], data["department"],
            data["attendance"], data["gpa"], status))

def search_student(students):
    """Search by ID or name."""
    print("\n--- Search Student ---")
    query = input("Enter Student ID or Name: ").strip().lower()

    found = False
    for sid, data in students.items():
        if query in sid.lower() or query in data["name"].lower():
            print("\nStudent Found:")
            print(f"ID: {sid}")
            print(f"Name: {data['name']}")
            print(f"Age: {data['age']}")
            print(f"Department: {data['department']}")
            print(f"Attendance: {data['attendance']:.1f}%")
            print(f"GPA: {data['gpa']:.2f}")
            print(f"Status: {'Eligible' if data['attendance'] >= 80 else 'Barred'}")
            found = True

    if not found:
        print("No student found.")

def update_attendance(students):
    """Update attendance for a student."""
    print("\n--- Update Attendance ---")
    sid = input("Enter Student ID: ").strip().upper()

    if sid not in students:
        print("Student not found.")
        return

    print(f"Current attendance for {students[sid]['name']}: {students[sid]['attendance']}%")
    new_att = get_float_input("Enter New Attendance %: ", 0, 100)

    students[sid]["attendance"] = new_att
    save_students(students)
    print("Attendance updated successfully.")

def delete_student(students):
    """Delete student after confirmation."""
    print("\n--- Delete Student ---")
    sid = input("Enter Student ID to delete: ").strip().upper()

    if sid not in students:
        print("Student not found.")
        return

    confirm = input(f"Delete {students[sid]['name']}? [y/N]: ").lower()
    if confirm == 'y':
        del students[sid]
        save_students(students)
        print("Student deleted.")
    else:
        print("Cancelled.")

def low_attendance_report(students):
    """Generate report of students below 80% attendance."""
    print("\n--- Low Attendance Report (<80%) ---")
    low_list = {sid: data for sid, data in students.items() if data["attendance"] < 80}

    if not low_list:
        print("All students are eligible.")
        return

    for sid, data in low_list.items():
        print(f"{sid} - {data['name']}: {data['attendance']:.1f}%")

def update_gpa(students):
    """Calculate GPA from 4 courses."""
    print("\n--- Update GPA ---")
    sid = input("Enter Student ID: ").strip().upper()

    if sid not in students:
        print("Student not found.")
        return

    print("Enter 4 course scores:")
    courses = ["IT101", "MTH101", "ENG101", "CSC101"]
    total_points = 0

    for course in courses:
        score = get_int_input(f"{course} Score [0-100]: ", 0, 100)
        if score >= 80: points = 4.0
        elif score >= 70: points = 3.0
        elif score >= 60: points = 2.0
        elif score >= 50: points = 1.0
        else: points = 0.0
        total_points += points
        print(f"{course}: {score} = {points} points")

    gpa = total_points / len(courses)
    students[sid]["gpa"] = round(gpa, 2)
    save_students(students)
    print(f"GPA updated: {gpa:.2f}")

# ---------- MENU LOOP ----------
def main():
    students = load_students()

    while True:
        print("\n" + "="*40)
        print(" LIMKOKWING STUDENT RECORD SYSTEM")
        print("="*40)
        print("1. Add Student")
        print("2. View All Students")
        print("3. Search Student")
        print("4. Update Attendance")
        print("5. Update GPA")
        print("6. Low Attendance Report")
        print("7. Delete Student")
        print("8. Exit")

        choice = input("Enter choice [1-8]: ").strip()

        if choice == '1':
            add_student(students)
        elif choice == '2':
            view_all_students(students)
        elif choice == '3':
            search_student(students)
        elif choice == '4':
            update_attendance(students)
        elif choice == '5':
            update_gpa(students)
        elif choice == '6':
            low_attendance_report(students)
        elif choice == '7':
            delete_student(students)
        elif choice == '8':
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Try again.")

if __name__ == "__main__":
    main()