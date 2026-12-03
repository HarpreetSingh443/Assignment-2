# GenAI acknowledgement: I used OpenAI ChatGPT for explanations of Python concepts, helping with python errors and review work while developing

# Class Grade Organiser: command-line interface and functions shared with the Tkinter GUI.
# Remove surrounding spaces and repeat the question until the user enters a value.
def read_non_blank(question):
    while True:
        answer = input(question).strip()
        if answer:
            return answer
        print("Please enter a value.")
# Use JSON to save and restore records and Matplotlib to plot subject results.
import json
import matplotlib.pyplot as plt
# Keep asking until the user enters a number between 0 and 100 inclusive.
def read_percentage(question):
    while True:
        try:
            value = float(input(question))
        except ValueError:
            print("Please enter a number, such as 75 or 75.5.")
            continue

        if 0 <= value <= 100:
            return value

        print("The percentage must be between 0 and 100.")
# Display each subject record with its mark, attendance and current support status.
def display_records(records):
    if not records:
        print("No student records to display.")
        return

    print(f"\nTotal records: {len(records)}")
    for student in records:
        status = get_support_status(student["grade"], student["attendance"])
        print(
            f"{student['student_id']} | {student['name']} | {student['subject']} | "
            f"Mark: {student['grade']} | Attendance: {student['attendance']}%"
            f" | Support: {status}"
        )
# Collect and validate one student–subject record before adding it to the list.    
def add_record(records):
    
    Student_id = read_non_blank("What is the student's ID number? ")
    
    student_name = None

    for record in records:
        if record["student_id"] == Student_id:
            student_name = record["name"]
            print(f"Found student {Student_id}: {student_name}")
            break

    if student_name is None:
        student_name = read_non_blank("What is the student's name? ")

    while True:
        subject = read_non_blank("Which subject is this mark for? ")

        duplicate_found = False
        for record in records:
            if (
                record["student_id"] == Student_id
                and record["subject"].casefold() == subject.casefold()
            ):
                duplicate_found = True
                break

        if duplicate_found:
            print(f"{Student_id} already has a record for {subject}. Enter another subject.")
            continue

        break

    #Read and validate each percentage separately.
    grade = read_percentage("What is the student's mark (0-100)? ")
    attendance = read_percentage("What is the student's attendance percentage (0-100)? ")

    student = {
        "student_id": Student_id,
        "name": student_name,
        "subject": subject,
        "grade": grade,
        "attendance": attendance,
    }
    records.append(student)  # Store the validated record.
    print(student)
    
# Return every subject record linked to the requested student ID. 
def find_records(records, student_id):
    matches = []

    for record in records:
        if record["student_id"] == student_id:
            matches.append(record)

    return matches

def find_subject_record(records, student_id, subject):
    for record in records:
        if (
            record["student_id"] == student_id
            and record["subject"].casefold() == subject.casefold()
        ):
            return record

    return None
# Check both percentages before changing either value in the selected record.
def update_results(records, student_id, subject, new_grade, new_attendance):
    if not (0 <= new_grade <= 100 and 0 <= new_attendance <= 100):
        return False

    record = find_subject_record(records, student_id, subject)
    if record is None:
        return False

    record["grade"] = new_grade
    record["attendance"] = new_attendance
    return True

def rename_student(records, student_id, new_name):
    matches = find_records(records, student_id)

    for record in matches:
        record["name"] = new_name

    return len(matches)

def rename_subject(records, student_id, old_subject, new_subject):
    new_subject = new_subject.strip()
    if not new_subject:
        return False

    record = find_subject_record(records, student_id, old_subject)
    if record is None:
        return False

    existing = find_subject_record(records, student_id, new_subject)
    if existing is not None and existing is not record:
        return False

    record["subject"] = new_subject
    return True
# Remove all subject records for the chosen ID and return the number removed.
def delete_subject_record(records, student_id, subject):
    record = find_subject_record(records, student_id, subject)
    if record is None:
        return False

    records.remove(record)
    return True

def delete_student(records, student_id):
    matches = find_records(records, student_id)

    for record in matches:
        records.remove(record)

    return len(matches)

def filter_by_subject(records, subject):
    requested_subject = subject.strip().casefold()

    return [
        record for record in records
        if record["subject"].casefold() == requested_subject
    ]

def sort_by_grade(records):
    return sorted(records, key=lambda record: record["grade"], reverse=True)

def sort_by_grade(records):
    return sorted(records, key=lambda record: record["grade"], reverse=True)

def prepare_graph_data(records):
    ranked_records = sort_by_grade(records)

    labels = [f"{record['name']} ({record['student_id']})" for record in ranked_records]
    grades = [record["grade"] for record in ranked_records]
    attendance = [record["attendance"] for record in ranked_records]

    return labels, grades, attendance

def plot_subject_results(records, subject):
    matches = filter_by_subject(records, subject)

    if not matches:
        print("No records found for this subject")
        return

    labels, grades, attendance = prepare_graph_data(matches)
    fig, axes = plt.subplots(2, 1, figsize=(10, 8))

    axes[0].bar(labels, grades)
    axes[0].set_title(f"{subject.strip()} Marks")
    axes[0].set_ylabel("Mark (%)")

    axes[1].bar(labels, attendance)
    axes[1].set_title(f"{subject.strip()} Attendance")
    axes[1].set_ylabel("Attendance (%)")

    for ax in axes:
        ax.set_ylim(0, 100)
        ax.tick_params(axis="x", labelrotation=45)

    fig.tight_layout()
    plt.show()
    
def calculate_averages(records):
    if not records:
        return None

    count = len(records)
    total_grade = sum(record["grade"] for record in records)
    total_attendance = sum(record["attendance"] for record in records)

    return {
        "average_grade": total_grade / count,
        "average_attendance": total_attendance / count,
    }
# Write the current records to a UTF-8 JSON file and report whether saving succeeded. 	
def save_records(records, filename):
    try:
        with open(filename, "w", encoding="utf-8") as file:
            json.dump(records, file, indent=4, ensure_ascii=False)
    except OSError:
        return False

    return True
# Check the complete dataset for valid fields, percentages, unique subjects and consistent names.
def validate_records(records):
    if not isinstance(records, list):
        return False

    required_keys = {"student_id", "name", "subject", "grade", "attendance"}
    seen_pairs = set()
    names_by_id = {}

    for record in records:
        if not isinstance(record, dict) or not required_keys.issubset(record):
            return False

        for key in ("student_id", "name", "subject"):
            value = record[key]
            if not isinstance(value, str) or not value.strip():
                return False

        for key in ("grade", "attendance"):
            value = record[key]
            if isinstance(value, bool) or not isinstance(value, (int, float)):
                return False
            if not (0 <= value <= 100):
                return False

        student_id = record["student_id"]
        name = record["name"]
        pair = (student_id, record["subject"].casefold())

        if pair in seen_pairs:
            return False
        if student_id in names_by_id and names_by_id[student_id] != name:
            return False

        seen_pairs.add(pair)
        names_by_id[student_id] = name

    return True

def load_records(filename):
    try:
        with open(filename, "r", encoding="utf-8") as file:
            loaded_records = json.load(file)
    except (OSError, json.JSONDecodeError, UnicodeDecodeError):
        return None

    if not validate_records(loaded_records):
        return None

    return loaded_records

def get_support_status(grade, attendance):
    if grade < 40 and attendance < 80:
        return "Academic and attendance support needed"
    elif grade < 40:
        return "Academic support needed"
    elif attendance < 80:
        return "Attendance support needed"
    else:
        return "No support flag"

# i aknowledge the use of GenAI in the development of this code. I used OpenAI ChatGPT for fixing errors in outputing the commandline.
# Create the session's record list and run the menu until the user chooses Exit.
def main():
    Students = []

    while True:
        print("\n1. Add record")
        print("2. View all records")
        print("3. Search by student ID")
        print("4. Rename student")
        print("5. Update mark and attendance")
        print("6. Rename subject")
        print("7. Delete subject record")
        print("8. Delete student and all their subjects")
        print("9. View subject records by grade")
        print("10. Save records")
        print("11. Load records")
        print("12. Plot subject results")
        print("13. Exit")

        choice = input("Choose an option: ").strip()

        if choice == "1":
            add_record(Students)
        elif choice == "2":
            display_records(Students)
        elif choice == "3":
            student_id = read_non_blank("Enter the student ID to search for: ")
            matches = find_records(Students, student_id)

            if matches:
                display_records(matches)
            else:
                print("No records found for that student ID.")
        elif choice == "4":
            student_id = read_non_blank("Enter the student ID to rename: ")
            matches = find_records(Students, student_id)

            if not matches:
                print("Student not found.")
            else:
                display_records(matches)
                new_name = read_non_blank("Enter the new name: ")
                updated = rename_student(Students, student_id, new_name)
                print(f"Records updated: {updated}")

        elif choice == "5":
            student_id = read_non_blank("Enter the student ID: ")
            subject = read_non_blank("Which subject do you want to update? ")
            record = find_subject_record(Students, student_id, subject)

            if record is None:
                print("Student subject record not found.")
            else:
                print(f"Current mark: {record['grade']}%")
                print(f"Current attendance: {record['attendance']}%")

                new_grade = read_percentage("Enter the new mark (0-100): ")
                new_attendance = read_percentage("Enter the new attendance (0-100): ")

                updated = update_results(Students, student_id, subject, new_grade, new_attendance)
                if updated:
                    print("Mark and attendance updated.")
                else:
                    print("Could not update the record.")
        elif choice == "6":
            student_id = read_non_blank("Enter the student ID: ")
            old_subject = read_non_blank("Which subject do you want to rename? ")
            record = find_subject_record(Students, student_id, old_subject)

            if record is None:
                print("Student subject record not found.")
            else:
                new_subject = read_non_blank("Enter the new subject name: ")
                if rename_subject(Students, student_id, old_subject, new_subject):
                    print(f"Subject updated to {new_subject}.")
                else:
                    print(f"{student_id} already has another record for {new_subject}.")

        elif choice == "7":
            student_id = read_non_blank("Enter the student ID: ")
            subject = read_non_blank("Which subject record do you want to delete? ")
            record = find_subject_record(Students, student_id, subject)

            if record is None:
                print("Student subject record not found.")
            else:
                display_records([record])
                confirmation = input("Type yes to delete this record: ").strip().casefold()

                if confirmation == "yes":
                    if delete_subject_record(Students, student_id, subject):
                        print("Subject record deleted.")
                    else:
                        print("Could not delete the subject record.")
                else:
                    print("Deletion cancelled.")

        elif choice == "8":
            student_id = read_non_blank("Enter the student ID to delete: ")
            matches = find_records(Students, student_id)

            if not matches:
                print("Student not found.")
            else:
                display_records(matches)
                confirmation = input(
                    f"All {len(matches)} subject records for {student_id} will be deleted. "
                    "Type yes to confirm: "
                ).strip().casefold()

                if confirmation == "yes":
                    deleted = delete_student(Students, student_id)
                    print(f"Records deleted: {deleted}")
                else:
                    print("Deletion cancelled.")

        elif choice == "9":
            subject = read_non_blank("Which subject do you want to view? ")
            matches = filter_by_subject(Students, subject)
            ranked_records = sort_by_grade(matches)
            display_records(ranked_records)

            averages = calculate_averages(matches)
            if averages is None:
                print("No results available to calculate averages.")
            else:
                print(f"Average grade: {averages['average_grade']:.2f}%")
                print(f"Average attendance: {averages['average_attendance']:.2f}%")

        elif choice == "10":
            if save_records(Students, "students.json"):
                print("Records saved.")
            else:
                print("Could not save records.")

        elif choice == "11":
            loaded_records = load_records("students.json")

            if loaded_records is None:
                print("Could not load records.")
            else:
                confirmation = input(
                    f"Replace the current records with {len(loaded_records)} saved records? "
                    "Type yes to confirm: "
                ).strip().casefold()

                if confirmation == "yes":
                    Students = loaded_records
                    print(f"Records loaded: {len(Students)}")
                else:
                    print("Loading cancelled.")

        elif choice == "12":
            subject = read_non_blank("Which subject do you want to plot? ")
            plot_subject_results(Students, subject)

        elif choice == "13":
            break
        else:
            print("Invalid choice. Please enter a number from 1 to 13.")
if __name__ == "__main__":
    main()
