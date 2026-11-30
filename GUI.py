import tkinter as tk


class GradeOrganiserApp:
    def __init__(self, root):
        self.root = root
        self.records = []
        self.root.title("Class Grade Organiser")
        self.root.geometry("1100x700")
        self.create_widgets()

    def create_widgets(self):
        form = tk.Frame(self.root)
        form.pack(padx=10, pady=10)

        tk.Label(form, text="Student ID").grid(row=0, column=0, sticky="w", padx=4, pady=4)
        self.id_entry = tk.Entry(form)
        self.id_entry.grid(row=0, column=1, padx=4, pady=4)

        tk.Label(form, text="Student name").grid(row=1, column=0, sticky="w", padx=4, pady=4)
        self.name_entry = tk.Entry(form)
        self.name_entry.grid(row=1, column=1, padx=4, pady=4)

        tk.Label(form, text="Subject").grid(row=2, column=0, sticky="w", padx=4, pady=4)
        self.subject_entry = tk.Entry(form)
        self.subject_entry.grid(row=2, column=1, padx=4, pady=4)

        tk.Label(form, text="Mark (0–100)").grid(row=3, column=0, sticky="w", padx=4, pady=4)
        self.grade_entry = tk.Entry(form)
        self.grade_entry.grid(row=3, column=1, padx=4, pady=4)

        tk.Label(form, text="Attendance (0–100)").grid(row=4, column=0, sticky="w", padx=4, pady=4)
        self.attendance_entry = tk.Entry(form)
        self.attendance_entry.grid(row=4, column=1, padx=4, pady=4)


if __name__ == "__main__":
    root = tk.Tk()
    app = GradeOrganiserApp(root)
    root.mainloop()
