# GenAI acknowledgement: I used OpenAI ChatGPT for explanations of GUI concepts, helping with GUI errors and review work while developing
# Import the window controls, results table and dialogs used by the interface.
import tkinter as tk
from tkinter import messagebox, ttk
# Reuse the text version's lookup, reporting and storage functions so both interfaces apply the same rules.
from Assignment1 import (
    calculate_averages,
    delete_student,
    filter_by_subject,
    find_records,
    find_subject_record,
    get_support_status,
    load_records,
    plot_subject_results,
    save_records,
    sort_by_grade,
)

# Keep the window, records and current selection together in one application instance.
class GradeOrganiserApp:
    def __init__(self, root):
        self.root = root
        self.records = []
        self.selected_record_key = None

        self.root.title("Class Grade Organiser")
        self.root.geometry("1100x700")

        self.create_widgets()
        self.create_search_area()
        self.create_table()
        self.refresh_table()
        
# Build the five editable fields and connect each record button to its action.
    def create_widgets(self):
        form = tk.Frame(self.root)
        form.pack(padx=10, pady=10)

        tk.Label(form, text="Student ID").grid(
            row=0, column=0, sticky="w", padx=4, pady=4
        )
        self.id_entry = tk.Entry(form)
        self.id_entry.grid(row=0, column=1, padx=4, pady=4)

        tk.Label(form, text="Student name").grid(
            row=1, column=0, sticky="w", padx=4, pady=4
        )
        self.name_entry = tk.Entry(form)
        self.name_entry.grid(row=1, column=1, padx=4, pady=4)

        tk.Label(form, text="Subject").grid(
            row=2, column=0, sticky="w", padx=4, pady=4
        )
        self.subject_entry = tk.Entry(form)
        self.subject_entry.grid(row=2, column=1, padx=4, pady=4)

        tk.Label(form, text="Mark (0–100)").grid(
            row=3, column=0, sticky="w", padx=4, pady=4
        )
        self.grade_entry = tk.Entry(form)
        self.grade_entry.grid(row=3, column=1, padx=4, pady=4)

        tk.Label(form, text="Attendance (0–100)").grid(
            row=4, column=0, sticky="w", padx=4, pady=4
        )
        self.attendance_entry = tk.Entry(form)
        self.attendance_entry.grid(row=4, column=1, padx=4, pady=4)

        add_button = tk.Button(form, text="Add record", command=self.add_record)
        add_button.grid(row=5, column=0, padx=4, pady=4)

        clear_button = tk.Button(form, text="Clear fields", command=self.clear_fields)
        clear_button.grid(row=5, column=1, padx=4, pady=4)

        update_button = tk.Button(
            form,
            text="Update selected record",
            command=self.update_selected_record,
        )
        update_button.grid(row=6, column=0, padx=4, pady=4)

        delete_button = tk.Button(
            form,
            text="Delete selected subject record",
            command=self.delete_selected_record,
        )
        delete_button.grid(row=6, column=1, padx=4, pady=4)

        save_button = tk.Button(form, text="Save records", command=self.save_to_file)
        save_button.grid(row=7, column=0, padx=4, pady=4)

        load_button = tk.Button(form, text="Load records", command=self.load_from_file)
        load_button.grid(row=7, column=1, padx=4, pady=4)

        delete_student_button = tk.Button(
            form,
            text="Delete student and all subjects",
            command=self.delete_whole_student,
        )
        delete_student_button.grid(row=8, column=0, columnspan=2, pady=4)

    def create_search_area(self):
        search = ttk.LabelFrame(self.root, text="Search and filter")
        search.pack(fill="x", padx=10, pady=4)

        ttk.Label(search, text="Student ID").grid(row=0, column=0, padx=4)
        self.search_id_entry = ttk.Entry(search)
        self.search_id_entry.grid(row=0, column=1, padx=4)

        ttk.Button(search, text="Search", command=self.search_by_id).grid(
            row=0, column=2
        )
        ttk.Button(search, text="Show all", command=self.refresh_table).grid(
            row=0, column=3
        )

        ttk.Label(search, text="Subject").grid(row=1, column=0, padx=4)
        self.filter_entry = ttk.Entry(search)
        self.filter_entry.grid(row=1, column=1, padx=4)

        ttk.Button(search, text="Filter", command=self.filter_subject).grid(
            row=1, column=2
        )
        ttk.Button(search, text="Statistics", command=self.show_statistics).grid(
            row=1, column=3
        )
        ttk.Button(search, text="Graphs", command=self.show_graphs).grid(
            row=1, column=4
        )

        self.view_status = ttk.Label(self.root)
        self.view_status.pack(anchor="w", padx=10)
        
# Create a six-column results table and allow one record to be selected at a time.
    def create_table(self):
        columns = ("student_id", "name", "subject", "grade", "attendance", "support")
        self.table = ttk.Treeview(
            self.root,
            columns=columns,
            show="headings",
            selectmode="browse",
        )

        for column, heading, width in (
            ("student_id", "Student ID", 100),
            ("name", "Name", 160),
            ("subject", "Subject", 170),
            ("grade", "Mark (%)", 90),
            ("attendance", "Attendance (%)", 120),
            ("support", "Support status", 320),
        ):
            self.table.heading(column, text=heading)
            self.table.column(column, width=width)

        self.table.pack(fill="both", expand=True, padx=10, pady=10)
        self.table.bind("<<TreeviewSelect>>", self.on_record_selected)

    def on_record_selected(self, event):
        selected = self.table.selection()
        if not selected:
            self.selected_record_key = None
            return

        values = self.table.item(selected[0], "values")
        self.clear_fields(deselect=False)

        # Keep the original ID and subject even if the entry boxes are edited.
        self.selected_record_key = (values[0], values[2])

        self.id_entry.insert(0, values[0])
        self.name_entry.insert(0, values[1])
        self.subject_entry.insert(0, values[2])
        self.grade_entry.insert(0, values[3])
        self.attendance_entry.insert(0, values[4])

    def refresh_table(self, records=None, description="Results"):
        self.clear_fields()

        # None means show all records. An empty filtered list means show no rows.
        if records is None:
            records = self.records
            self.search_id_entry.delete(0, tk.END)
            self.filter_entry.delete(0, tk.END)
            description = "All records"

        summary = f"{len(records)} records" if records else "No records found."
        self.view_status.configure(text=f"{description}: {summary}")

        for row_id in self.table.get_children():
            self.table.delete(row_id)

        for record in records:
            status = get_support_status(record["grade"], record["attendance"])
            self.table.insert(
                "",
                "end",
                values=(
                    record["student_id"],
                    record["name"],
                    record["subject"],
                    record["grade"],
                    record["attendance"],
                    status,
                ),
            )

    def search_by_id(self):
        student_id = self.search_id_entry.get().strip()
        if not student_id:
            messagebox.showerror("Search", "Enter a student ID.")
            return

        matches = find_records(self.records, student_id)
        self.refresh_table(matches, f"Student ID {student_id}")

    def filter_subject(self):
        subject = self.filter_entry.get().strip()
        if not subject:
            messagebox.showerror("Filter", "Enter a subject.")
            return

        matches = filter_by_subject(self.records, subject)
        ranked_records = sort_by_grade(matches)
        self.refresh_table(ranked_records, f"{subject} (highest mark first)")

    def show_statistics(self):
        subject = self.filter_entry.get().strip()
        if not subject:
            messagebox.showerror("Statistics", "Enter a subject.")
            return

        matches = filter_by_subject(self.records, subject)
        averages = calculate_averages(matches)

        if averages is None:
            messagebox.showinfo("Statistics", "No results available.")
            return

        messagebox.showinfo(
            "Subject statistics",
            f"{subject} | {len(matches)} records\n"
            f"Average mark: {averages['average_grade']:.2f}%\n"
            f"Average attendance: {averages['average_attendance']:.2f}%",
        )

    def show_graphs(self):
        subject = self.filter_entry.get().strip()
        if not subject:
            messagebox.showerror("Graphs", "Enter a subject.")
            return

        if not filter_by_subject(self.records, subject):
            messagebox.showinfo("Graphs", "No results available.")
            return

        plot_subject_results(self.records, subject)

    def add_record(self):
        student_id = self.id_entry.get().strip()
        name = self.name_entry.get().strip()
        subject = self.subject_entry.get().strip()
        grade_text = self.grade_entry.get().strip()
        attendance_text = self.attendance_entry.get().strip()

        if not student_id or not name or not subject:
            messagebox.showerror("Missing details", "Enter a student ID, name and subject.")
            return

        try:
            grade = float(grade_text)
            attendance = float(attendance_text)
        except ValueError:
            messagebox.showerror("Invalid percentage", "Mark and attendance must be numbers.")
            return

        if not (0 <= grade <= 100 and 0 <= attendance <= 100):
            messagebox.showerror(
                "Invalid percentage",
                "Mark and attendance must both be between 0 and 100.",
            )
            return

        for record in self.records:
            if (
                record["student_id"] == student_id
                and record["subject"].casefold() == subject.casefold()
            ):
                messagebox.showerror(
                    "Duplicate record",
                    f"{student_id} already has a record for {subject}.",
                )
                return

        for record in self.records:
            if record["student_id"] == student_id:
                stored_name = record["name"]
                if name != stored_name:
                    messagebox.showinfo(
                        "Existing student",
                        f"{student_id} is registered as {stored_name}. "
                        "The existing name will be used.",
                    )
                name = stored_name
                break

        student = {
            "student_id": student_id,
            "name": name,
            "subject": subject,
            "grade": grade,
            "attendance": attendance,
        }
        self.records.append(student)
        self.refresh_table()

    def update_selected_record(self):
        if self.selected_record_key is None:
            messagebox.showerror("No selection", "Select a record to update.")
            return

        original_id, original_subject = self.selected_record_key
        record = find_subject_record(self.records, original_id, original_subject)

        if record is None:
            messagebox.showerror("Record not found", "The selected record could not be found.")
            return

        student_id = self.id_entry.get().strip()
        name = self.name_entry.get().strip()
        subject = self.subject_entry.get().strip()
        grade_text = self.grade_entry.get().strip()
        attendance_text = self.attendance_entry.get().strip()

        if student_id != original_id:
            messagebox.showerror(
                "Invalid student ID",
                "Student ID cannot be changed when updating a record.",
            )
            return

        if not name or not subject:
            messagebox.showerror("Missing details", "Enter a student name and subject.")
            return

        try:
            grade = float(grade_text)
            attendance = float(attendance_text)
        except ValueError:
            messagebox.showerror("Invalid percentage", "Mark and attendance must be numbers.")
            return

        if not (0 <= grade <= 100 and 0 <= attendance <= 100):
            messagebox.showerror(
                "Invalid percentage",
                "Mark and attendance must both be between 0 and 100.",
            )
            return

        existing = find_subject_record(self.records, original_id, subject)
        if existing is not None and existing is not record:
            messagebox.showerror(
                "Duplicate subject",
                f"{original_id} already has a record for {subject}.",
            )
            return

        record["subject"] = subject
        record["grade"] = grade
        record["attendance"] = attendance

        # A student's name must match across all subjects for that ID.
        for student_record in self.records:
            if student_record["student_id"] == original_id:
                student_record["name"] = name

        self.refresh_table()
# Ask for confirmation before removing the selected student's single subject record.
    def delete_selected_record(self):
        if self.selected_record_key is None:
            messagebox.showerror("No selection", "Select a record to delete.")
            return

        original_id, original_subject = self.selected_record_key
        record = find_subject_record(self.records, original_id, original_subject)

        if record is None:
            messagebox.showerror("Record not found", "The selected record could not be found.")
            return

        confirmed = messagebox.askyesno(
            "Delete subject record",
            f"Delete the {record['subject']} record for {record['name']} ({original_id})?",
        )
        if not confirmed:
            return

        self.records.remove(record)
        self.refresh_table()

    def delete_whole_student(self):
        if self.selected_record_key is None:
            messagebox.showerror("Delete student", "Select a student record first.")
            return

        student_id, _ = self.selected_record_key
        matches = find_records(self.records, student_id)
        if not matches:
            messagebox.showerror("Delete student", "Student not found.")
            return

        confirmed = messagebox.askyesno(
            "Delete student",
            f"Delete all {len(matches)} subject records "
            f"for {matches[0]['name']} ({student_id})?",
        )
        if not confirmed:
            return

        delete_student(self.records, student_id)
        self.refresh_table()
# Save the records currently in memory and display the outcome in a dialog.
    def save_to_file(self):
        if save_records(self.records, "students.json"):
            messagebox.showinfo("Save records", "Records saved.")
        else:
            messagebox.showerror("Save records", "Could not save records.")

    def load_from_file(self):
        loaded_records = load_records("students.json")

        if loaded_records is None:
            messagebox.showerror("Load records", "Could not load records from students.json.")
            return

        confirmed = messagebox.askyesno(
            "Load records",
            f"Replace your {len(self.records)} current records with "
            f"{len(loaded_records)} saved records?",
        )
        if not confirmed:
            return

        self.records = loaded_records
        self.refresh_table()

    def clear_fields(self, deselect=True):
        if deselect:
            selected = self.table.selection()
            if selected:
                self.table.selection_remove(*selected)

        self.id_entry.delete(0, tk.END)
        self.name_entry.delete(0, tk.END)
        self.subject_entry.delete(0, tk.END)
        self.grade_entry.delete(0, tk.END)
        self.attendance_entry.delete(0, tk.END)
        self.selected_record_key = None


if __name__ == "__main__":
    root = tk.Tk()
    app = GradeOrganiserApp(root)
    root.mainloop()
