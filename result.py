import csv
import os
from tkinter import *
from tkinter import ttk, messagebox

class ResultClass:
    def __init__(self, root):
        self.root = root
        self.root.title("Marksheet Management System")
        self.root.geometry("1380x750+0+0")
        self.root.config(bg="white")

        # Title
        title = Label(self.root, text="Add Student Result", font=("Bookman old style", 20, "bold"), bg="orange", fg="#262626")
        title.place(x=10, y=15, relwidth=1, height=50)

        # Variables
        self.var_roll = StringVar()
        self.var_name = StringVar()
        self.var_course = StringVar()
        self.var_marks = StringVar()
        self.var_fullmarks = StringVar()
        self.rollist = []
        self.courselist = ["Data Structure & Algorithm", "Python Programming", "Operating System", "DLM","Discrete Maths"]

        # Load student data
        self.load_student_data()

        # Widgets
        lbl_select = Label(self.root, text="Select Student", font=("goudy old style", 20, "bold"), bg="white").place(x=50, y=100)
        lbl_name = Label(self.root, text="Name", font=("goudy old style", 20, "bold"), bg="white").place(x=50, y=160)
        lbl_courses = Label(self.root, text="Courses", font=("goudy old style", 20, "bold"), bg="white").place(x=50, y=220)
        lbl_marks = Label(self.root, text="Marks Obtained", font=("goudy old style", 20, "bold"), bg="white").place(x=50, y=280)
        lbl_fullmarks = Label(self.root, text="Full Marks", font=("goudy old style", 20, "bold"), bg="white").place(x=50, y=340)

        # Combobox to select student
        self.txt_student = ttk.Combobox(self.root, textvariable=self.var_roll, values=self.rollist,
                                         font=("goudy old style", 15, "bold"), state="readonly", justify=CENTER)
        self.txt_student.place(x=280, y=100, width=200)

        self.txt_student.set("Select")
        btn_search = Button(self.root, text="Search", font=("goudy old style", 15, "bold"), bg="#03a9f4",
                            fg="white", cursor="hand2", command=self.search_student).place(x=500, y=100, width=120, height=30)

        # Entry fields
        txt_name = Entry(self.root, textvariable=self.var_name, font=("goudy old style", 15, "bold"), bg="lightyellow")
        txt_name.place(x=280, y=160, width=350)

        # Combobox for course selection
        self.txt_course = ttk.Combobox(self.root, textvariable=self.var_course, values=self.courselist,
                                       font=("goudy old style", 15, "bold"), state="readonly", justify=CENTER)
        self.txt_course.place(x=280, y=220, width=350)
        self.txt_course.set("Select Course")

        txt_marks = Entry(self.root, textvariable=self.var_marks, font=("goudy old style", 15, "bold"), bg="lightyellow")
        txt_marks.place(x=280, y=280, width=350)
        txt_fullmarks = Entry(self.root, textvariable=self.var_fullmarks, font=("goudy old style", 15, "bold"), bg="lightyellow")
        txt_fullmarks.place(x=280, y=340, width=350)

        # Buttons
        btn_add = Button(self.root, text="Submit", font=("TIMES NEW ROMAN", 15), bg="Lightgreen", 
                         activebackground="lightgreen", cursor="hand2", command=self.add_result).place(x=300, y=420, width=120, height=35)
        btn_clear = Button(self.root, text="Clear", font=("TIMES NEW ROMAN", 15), bg="Lightgray", 
                           activebackground="lightgray", cursor="hand2", command=self.clear_fields).place(x=430, y=420, width=120, height=35)

        # Treeview for displaying results
        self.result_tree = ttk.Treeview(self.root, columns=("Student Name", "Course", "Marks Obtained", "Full Marks"), show="headings")
        self.result_tree.heading("Student Name", text="Student Name")
        self.result_tree.heading("Course", text="Course")
        self.result_tree.heading("Marks Obtained", text="Marks Obtained")
        self.result_tree.heading("Full Marks", text="Full Marks")
        self.result_tree.column("Student Name", width=200)
        self.result_tree.column("Course", width=150)
        self.result_tree.column("Marks Obtained", width=150)
        self.result_tree.column("Full Marks", width=150)
        self.result_tree.place(x=700, y=100, width=600, height=600)

    def load_student_data(self):
        if os.path.exists("student.csv"):
            with open("student.csv", "r") as file:
                reader = csv.reader(file)
                for row in reader:
                    if row:  # check if the row is not empty
                        self.rollist.append(row[0])  # Assuming the roll number is in the first column

    def search_student(self):
        roll_no = self.var_roll.get()
        found = False
        
        if roll_no in self.rollist:
            with open("student.csv", "r") as file:
                reader = csv.reader(file)
                for row in reader:
                    if row and row[0] == roll_no:  # If roll number matches
                        self.var_name.set(row[1])  # Assuming name is in second column
                        # Set other fields to blank
                        self.var_course.set("Select Course")  # Set to default
                        self.var_marks.set("")  # Clear marks field
                        self.var_fullmarks.set("")  # Clear full marks field
                        found = True
                        break

        if not found:
            messagebox.showerror("Error", "Student not found!")

    def add_result(self):
        name = self.var_name.get()
        course = self.var_course.get()
        marks = self.var_marks.get()
        full_marks = self.var_fullmarks.get()

        if name and course != "Select Course" and marks.isdigit() and full_marks.isdigit():
            # Insert data into the Treeview
            self.result_tree.insert("", "end", values=(name, course, marks, full_marks))
            
            # Save the result to CSV
            with open("results.csv", "a", newline="") as file:
                writer = csv.writer(file)
                writer.writerow([self.var_roll.get(), name, course, marks, full_marks])
            
            self.clear_fields()
        else:
            messagebox.showerror("Error", "Please fill all fields correctly!")

    def clear_fields(self):
        self.var_roll.set("Select Roll No.")
        self.var_name.set("")
        self.var_course.set("Select Course")
        self.var_marks.set("")
        self.var_fullmarks.set("")

if __name__ == "__main__":
    root = Tk()
    obj = ResultClass(root)
    root.mainloop()
