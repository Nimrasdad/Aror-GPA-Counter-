import tkinter as tk
from tkinter import ttk

class GPACalculator:
    def __init__(self, root):
        self.root = root
        self.root.title("AROR GPA Calculator")

        # Create main frame
        self.main_frame = tk.Frame(self.root)
        self.main_frame.pack(padx=10, pady=10)

        # Create table frame
        self.table_frame = tk.Frame(self.main_frame)
        self.table_frame.pack()

        # Create table headers
        tk.Label(self.table_frame, text="Subject").grid(row=0, column=0)
        tk.Label(self.table_frame, text="Type").grid(row=0, column=1)
        tk.Label(self.table_frame, text="Marks").grid(row=0, column=2)
        tk.Label(self.table_frame, text="Credit Hours").grid(row=0, column=3)
        tk.Label(self.table_frame, text="Grade").grid(row=0, column=4)

        # Create table rows
        self.rows = []
        self.add_row()

        # Create buttons
        tk.Button(self.main_frame, text="Add Subject", command=self.add_row).pack()
        tk.Button(self.main_frame, text="Calculate GPA", command=self.calculate_gpa).pack()

        # Create result label
        self.result_label = tk.Label(self.main_frame, text="")
        self.result_label.pack()

    def add_row(self):
        row = []
        row.append(tk.Entry(self.table_frame))
        row.append(ttk.Combobox(self.table_frame, values=["Theory", "Practical"]))
        row.append(tk.Entry(self.table_frame))
        row.append(tk.Entry(self.table_frame))
        row.append(tk.Label(self.table_frame, text="-"))

        row[0].grid(row=len(self.rows) + 1, column=0)
        row[1].grid(row=len(self.rows) + 1, column=1)
        row[2].grid(row=len(self.rows) + 1, column=2)
        row[3].grid(row=len(self.rows) + 1, column=3)
        row[4].grid(row=len(self.rows) + 1, column=4)

        self.rows.append(row)

    def calculate_gpa(self):
        total_qp = 0
        total_credits = 0

        for row in self.rows:
            subject = row[0].get()
            type = row[1].get()
            marks = float(row[2].get())
            credits = float(row[3].get())

            if type == "Theory":
                grade, gp = self.get_theory_grade_and_point(marks)
            else:
                grade, gp = self.get_practical_grade_and_point(marks)

            row[4]['text'] = grade
            total_qp += gp * credits
            total_credits += credits

        if total_credits == 0:
            self.result_label['text'] = "Please enter valid data."
            return

        gpa = total_qp / total_credits
        self.result_label['text'] = f"Your Semester GPA: {gpa:.2f}"

    def get_theory_grade_and_point(self, marks):
        if marks >= 94: return ["A+", 4.00]
        if marks >= 90: return ["A", 3.88]
        if marks >= 87: return ["A-", 3.50]
        if marks >= 83: return ["B+", 3.33]
        if marks >= 80: return ["B", 3.00]
        if marks >= 75: return ["B-", 2.88]
        if marks >= 71: return ["C+", 2.67]
        if marks >= 68: return ["C", 2.50]
        if marks >= 64: return ["C-", 2.33]
        if marks >= 61: return ["D", 2.00]
        if marks >= 60: return ["D-", 1.70]
        return ["F", 0.00]

    def get_practical_grade_and_point(self, marks):
         if marks >= 47: return ["A+", 4.00]
        if marks >= 45: return ["A", 3.88]
        if marks >= 43.5: return ["A-", 3.50]
        if marks >= 41.5: return ["B+", 3.33]
        if marks >= 40: return ["B", 3.00]
        if marks >= 37.5: return ["B-", 2.88]
        if marks >= 35.5: return ["C+", 2.67]
        if marks >= 34: return ["C", 2.50]
        if marks >= 32: return ["C-", 2.33]
        if marks >= 30.5: return ["D", 2.00]
        if marks >= 30: return ["D-", 1.70]
        return ["F", 0.00]

if __name__ == "__main__":
    root = tk.Tk()
    app = GPACalculator(root)
    root.mainloop()