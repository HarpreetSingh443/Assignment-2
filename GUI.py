import tkinter as tk


class GradeOrganiserApp:
    def __init__(self, root):
        self.root = root
        self.records = []
        self.root.title("Class Grade Organiser")
        self.root.geometry("1100x700")


if __name__ == "__main__":
    root = tk.Tk()
    app = GradeOrganiserApp(root)
    root.mainloop()
