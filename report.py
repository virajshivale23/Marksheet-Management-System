import csv
import os
from tkinter import *
from tkinter import ttk, messagebox

class ReportClass:
    def __init__(self, root):
        self.root = root
        self.root.title("Student Report")
        self.root.geometry("800x600")
        self.root.config(bg="white")

        # Create results.csv if it does not exist
        if not os.path.exists("results.csv"):
            with open("results.csv", "w", newline='') as file:
                writer = csv.writer(file)
                writer.writerow(["Roll Number", "Student Name", "Course", "Marks Obtained", "Full Marks"])  # Add header

        # Title
        title = Label(self.root, text="Student Report Card", font=("Bookman Old Style", 20, "bold"), bg="orange", fg="#262626")
        title.pack(fill=X)

        # Entry for roll number
        self.var_roll = StringVar()
        lbl_roll = Label(self.root, text="Enter Roll Number:", font=("Goudy Old Style", 15), bg="white")
        lbl_roll.pack(pady=10)

        self.txt_roll = Entry(self.root, textvariable=self.var_roll, font=("Goudy Old Style", 15), bg="lightyellow")
        self.txt_roll.pack(pady=10)

        # Search Button
        btn_search = Button(self.root, text="Search", font=("Goudy Old Style", 15), bg="#03a9f4", fg="white", command=self.load_report_data)
        btn_search.pack(pady=10)

        # Label for displaying student name
        self.lbl_student_name = Label(self.root, text="", font=("Goudy Old Style", 15, "bold"), bg="white")
        self.lbl_student_name.pack(pady=10)

        # Treeview for displaying reports
        self.report_tree = ttk.Treeview(self.root, columns=("Course", "Marks Obtained", "Full Marks", "Percentage"), show="headings")
        self.report_tree.heading("Course", text="Course")
        self.report_tree.heading("Marks Obtained", text="Marks Obtained")
        self.report_tree.heading("Full Marks", text="Full Marks")
        self.report_tree.heading("Percentage", text="Percentage (%)")
        
        # Set column widths
        self.report_tree.column("Course", width=200)
        self.report_tree.column("Marks Obtained", width=120)
        self.report_tree.column("Full Marks", width=120)
        self.report_tree.column("Percentage", width=120)

        self.report_tree.pack(fill=BOTH, expand=TRUE, padx=10, pady=10)

        # Scrollbars
        self.scroll_y = Scrollbar(self.root, orient=VERTICAL, command=self.report_tree.yview)
        self.report_tree.configure(yscroll=self.scroll_y.set)
        self.scroll_y.pack(side=RIGHT, fill=Y)

        # Label for total marks
        self.lbl_total = Label(self.root, text="", font=("Goudy Old Style", 15), bg="white")
        self.lbl_total.pack(pady=10)

        # Label for Pass/Fail status
        self.lbl_status = Label(self.root, text="", font=("Goudy Old Style", 15, "bold"), bg="white")
        self.lbl_status.pack(pady=10)

        # Place the Delete button in the lower left corner
        btn_delete = Button(self.root, text="Delete Marks", font=("Goudy Old Style", 15), bg="red", fg="white", command=self.delete_marks)
        btn_delete.pack(side=LEFT, padx=10, pady=10)

        self.student_data = {}  # Dictionary to store student data for deletion

    def load_report_data(self):
        roll_number = self.var_roll.get().strip()  # Strip any spaces

        # Input validation
        if not roll_number:
            messagebox.showerror("Error", "Please enter a roll number.")
            return

        # Clear previous results
        self.clear_report()

        total_marks = 0
        total_full_marks = 0
        found = False
        student_name = ""
        courses_seen = set()  # To track courses already added

        # Check if the CSV file exists
        if not os.path.exists("results.csv"):
            messagebox.showerror("Error", "The file 'results.csv' does not exist.")
            return

        # Load results from the CSV file
        with open("results.csv", "r") as file:
            reader = csv.reader(file)
            for row in reader:
                if len(row) < 5 or not row[0].strip():
                    continue

                if row[0] == roll_number:  # Check if the roll number matches
                    found = True
                    student_name = row[1]
                    course = row[2]

                    # Check if the course has already been displayed
                    if course not in courses_seen:
                        courses_seen.add(course)  # Add course to the seen set
                        marks = int(row[3])
                        full_marks = int(row[4])

                        percentage = (marks / full_marks) * 100 if full_marks > 0 else 0
                        self.report_tree.insert("", "end", values=(course, marks, full_marks, f"{percentage:.2f}"))

                        total_marks += marks
                        total_full_marks += full_marks

                        # Store the course and marks for deletion
                        if roll_number not in self.student_data:
                            self.student_data[roll_number] = {}
                        self.student_data[roll_number][course] = (marks, full_marks)

            if found:
                self.lbl_student_name.config(text=f"Student Name: {student_name}")
                if total_full_marks > 0:
                    total_percentage = (total_marks / total_full_marks) * 100
                    self.lbl_total.config(text=f"Total Marks: {total_marks} / {total_full_marks} | Total Percentage: {total_percentage:.2f}%")

                    # Display Pass/Fail Status
                    if total_percentage >= 35:
                        self.lbl_status.config(text="Status: Pass", fg="green")
                    else:
                        self.lbl_status.config(text="Status: Fail", fg="red")
                else:
                    self.lbl_total.config(text=f"Total Marks: {total_marks} / {total_full_marks}")
                    self.lbl_status.config(text="")
            else:
                messagebox.showerror("Error", "Student not found or no results available.")

    def delete_marks(self):
        roll_number = self.var_roll.get().strip()  # Get the roll number

        # Input validation
        if not roll_number or roll_number not in self.student_data:
            messagebox.showerror("Error", "Please enter a valid roll number with existing data.")
            return

        # Get the selected course from the Treeview
        selected_item = self.report_tree.selection()
        if not selected_item:
            messagebox.showerror("Error", "Please select a course to delete.")
            return

        # Get the course name from the selected item
        selected_course = self.report_tree.item(selected_item, "values")[0]

        # Delete the course data from the CSV
        self.update_csv(roll_number, selected_course)

        # Clear the report and reload data
        self.clear_report()
        self.load_report_data()

    def update_csv(self, roll_number, course_to_delete):
        """Update the CSV file by removing the specified course marks for the given roll number."""
        if not os.path.exists("results.csv"):
            messagebox.showerror("Error", "The file 'results.csv' does not exist.")
            return

        rows = []
        with open("results.csv", "r") as file:
            reader = csv.reader(file)
            for row in reader:
                if row[0] == roll_number and row[2] == course_to_delete:
                    continue  # Skip the row to delete
                rows.append(row)

        # Write back the remaining rows to the CSV file
        with open("results.csv", "w", newline='') as file:
            writer = csv.writer(file)
            writer.writerows(rows)

    def clear_report(self):
        """Clear the treeview and labels for new search results."""
        for i in self.report_tree.get_children():
            self.report_tree.delete(i)
        self.lbl_student_name.config(text="")
        self.lbl_total.config(text="")
        self.lbl_status.config(text="")  # Clear status

if __name__ == "__main__":
    root = Tk()
    obj = ReportClass(root)
    root.mainloop()


