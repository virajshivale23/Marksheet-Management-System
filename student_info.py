import csv
import os
from tkinter import *
from tkinter import ttk, messagebox

class StudentClass:
    def __init__(self, root):
        self.root = root
        self.root.title("Marks Management System")
        self.root.geometry("1380x750+0+0")
        self.root.config(bg="white")

        # Title
        title = Label(self.root, text="Student Details", font=("Bookman old style", 20, "bold"), bg="blue", fg="white")
        title.place(x=10, y=15, relwidth=1, height=40)

        # Variables
        self.var_roll = StringVar()
        self.var_studentname = StringVar()
        self.var_yearofstudying = StringVar()
        self.var_enrollmentnumber = StringVar() 
        self.var_searchstudentname = StringVar() 
        self.var_email = StringVar()
        self.var_contact = StringVar()
        self.var_gender = StringVar()
        self.var_address = StringVar()
        self.var_dob = StringVar()

        # Course data list
        self.course_data = []

        # Load saved course data from file
        self.load_course_data()

        # Labels and Entry fields
        lbl_studentname = Label(self.root, text="Student Name:", font=("Arial", 15, "bold"), bg="white").place(x=10, y=80)
        lbl_roll = Label(self.root, text="ROLLNO. :", font=("Arial", 15, "bold"), bg="white").place(x=10, y=140)
        lbl_yearofstudying = Label(self.root, text="Year of Studying : ", font=("Arial", 15, "bold"), bg="white").place(x=10, y=200)
        lbl_enrollmentnumbers = Label(self.root, text="Enrollment Number : ", font=("Arial", 15, "bold"), bg="white").place(x=10, y=260)
        lbl_email = Label(self.root, text="Enter Email ID : ", font=("Arial", 15, "bold"), bg="white").place(x=10, y=320)
        lbl_contact = Label(self.root, text="Contact No. : ", font=("Arial", 15, "bold"), bg="white").place(x=10, y=380)
        lbl_gender = Label(self.root, text="Gender ", font=("Arial", 15, "bold"), bg="white").place(x=10, y=440)
        lbl_address = Label(self.root, text="Address: ", font=("Arial", 15, "bold"), bg="white").place(x=10, y=560)
        lbl_dob = Label(self.root, text="DOB: ", font=("Arial", 15, "bold"), bg="white").place(x=10, y=500)

        # Entry fields
        self.txt_roll = Entry(self.root, textvariable=self.var_roll, font=("Arial", 15, "bold"), bg="lightyellow")
        self.txt_roll.place(x=200, y=140)
        self.txt_studentname = Entry(self.root, textvariable=self.var_studentname, font=("Arial", 15, "bold"), bg="lightyellow")
        self.txt_studentname.place(x=200, y=80, width=390)
        self.txt_yearofstudying = Entry(self.root, textvariable=self.var_yearofstudying, font=("Arial", 15, "bold"), bg="lightyellow")
        self.txt_yearofstudying.place(x=200, y=200)
        self.txt_enrollmentnumbers = Entry(self.root, textvariable=self.var_enrollmentnumber, font=("Arial", 15, "bold"), bg="lightyellow")
        self.txt_enrollmentnumbers.place(x=200, y=260)
        self.txt_email = Entry(self.root, textvariable=self.var_email, font=("Arial", 15, "bold"), bg="lightyellow")
        self.txt_email.place(x=200, y=320, width=390)
        self.txt_contact = Entry(self.root, textvariable=self.var_contact, font=("Arial", 15, "bold"), bg="lightyellow")
        self.txt_contact.place(x=200, y=380)
        txt_gender = ttk.Combobox(self.root, textvariable=self.var_gender, values=("Male", "Female", "Other"), font=("Arial", 15, "bold"), state="readonly", justify=CENTER)
        txt_gender.place(x=200, y=440)
        self.txt_dob = Entry(self.root, textvariable=self.var_dob, font=("Arial", 15, "bold"), bg="lightyellow")
        self.txt_dob.place(x=200, y=500)
        self.txt_address = Entry(self.root, textvariable=self.var_address, font=("Arial", 15, "bold"), bg="lightyellow")
        self.txt_address.place(x=200, y=560, width=400, height=100)

        # Search Bar
        lbl_searchstudentname = Label(self.root, text="Student Name:", font=("Arial", 15, "bold"), bg="white").place(x=820, y=80)
        self.txt_searchstudentname = Entry(self.root, textvariable=self.var_searchstudentname, font=("Arial", 15), bg="lightyellow")
        self.txt_searchstudentname.place(x=960, y=80, width=300)
        Button(self.root, text="Search", font=("Arial", 15), bg="green", fg="white", command=self.search_course).place(x=1260, y=80, width=100, height=30)

        # Buttons
        Button(self.root, text="Save", font=("Arial", 15), bg="blue", fg="white", command=self.save_course).place(x=150, y=700, width=100, height=40)
        Button(self.root, text="Update", font=("Arial", 15), bg="#4caf50", fg="white", command=self.update_course).place(x=300, y=700, width=100, height=40)
        Button(self.root, text="Delete", font=("Arial", 15), bg="red", fg="white", command=self.delete_course).place(x=450, y=700, width=100, height=40)
        Button(self.root, text="Clear", font=("Arial", 15), bg="#607d8b", fg="white", command=self.clear_fields).place(x=600, y=700, width=100, height=40)

        # Course table frame
        self.C_Frame = Frame(self.root, border=2, relief=RIDGE)
        self.C_Frame.place(x=820, y=140, width=470, height=400)

        # Scrollbars
        scrolly = Scrollbar(self.C_Frame, orient=VERTICAL)
        scrollx = Scrollbar(self.C_Frame, orient=HORIZONTAL)
        scrollx.pack(side=BOTTOM, fill=X)
        scrolly.pack(side=RIGHT, fill=Y)

        # Course table
        self.studenttable = ttk.Treeview(self.C_Frame, columns=("Sr.No", "Roll Number", "Student Name", "Enrollment Number", "Email", "Contact No.", "Gender", "DOB", "Address"), xscrollcommand=scrollx.set, yscrollcommand=scrolly.set)
        self.studenttable.heading("Sr.No", text="Sr.No")
        self.studenttable.heading("Roll Number", text="Roll Number")
        self.studenttable.heading("Student Name", text="Student Name")
        self.studenttable.heading("Enrollment Number", text="Enrollment Number")
        self.studenttable.heading("Email", text="Email")
        self.studenttable.heading("Contact No.", text="Contact No.")
        self.studenttable.heading("Gender", text="Gender")
        self.studenttable.heading("DOB", text="DOB")
        self.studenttable.heading("Address", text="Address")

        self.studenttable["show"] = "headings"
        self.studenttable.column("Sr.No", width=30)
        self.studenttable.column("Roll Number", width=100)
        self.studenttable.column("Student Name", width=150)
        self.studenttable.column("Enrollment Number", width=150)
        self.studenttable.column("Email", width=150)
        self.studenttable.column("Contact No.", width=100)
        self.studenttable.column("Gender", width=80)
        self.studenttable.column("DOB", width=100)
        self.studenttable.column("Address", width=150)

        self.studenttable.pack(fill=BOTH, expand=1)
        scrolly.config(command=self.studenttable.yview)
        scrollx.config(command=self.studenttable.xview)

        # Load data on startup
        self.load_data()

        # Bind selection event
        self.studenttable.bind("<ButtonRelease-1>", self.select_student)

    def load_course_data(self):
        if os.path.exists("student.csv"):
            with open("student.csv", "r") as file:
                reader = csv.reader(file)
                self.course_data = list(reader)

    def save_course(self):
        if not self.var_roll.get() or not self.var_studentname.get():
            messagebox.showwarning("Warning", "Please fill all the fields.")
            return

        # Check for duplicates based on roll number
        for data in self.course_data:
            if data[0] == self.var_roll.get():
                messagebox.showwarning("Warning", "Roll number already exists.")
                return

        # Save student details to CSV file
        with open("student.csv", "a", newline='') as file:
            writer = csv.writer(file)
            writer.writerow([self.var_roll.get(),
                             self.var_studentname.get(),
                             self.var_enrollmentnumber.get(),
                             self.var_email.get(),
                             self.var_contact.get(),
                             self.var_gender.get(),
                             self.var_dob.get(),
                             self.var_address.get(),
                             self.var_yearofstudying.get()])
        
        self.course_data.append([self.var_roll.get(),
                                 self.var_studentname.get(),
                                 self.var_enrollmentnumber.get(),
                                 self.var_email.get(),
                                 self.var_contact.get(),
                                 self.var_gender.get(),
                                 self.var_dob.get(),
                                 self.var_address.get(),
                                 self.var_yearofstudying.get()])
        
        messagebox.showinfo("Success", "Student details saved successfully.")
        self.load_data()  # Refresh data displayed
        self.clear_fields()

    def update_course(self):
        if not self.var_roll.get():
            messagebox.showwarning("Warning", "Please select a student to update.")
            return

        # Update the course data list
        for index, data in enumerate(self.course_data):
            if data[0] == self.var_roll.get():
                self.course_data[index] = [self.var_roll.get(),
                                            self.var_studentname.get(),
                                            self.var_enrollmentnumber.get(),
                                            self.var_email.get(),
                                            self.var_contact.get(),
                                            self.var_gender.get(),
                                            self.var_dob.get(),
                                            self.var_address.get(),
                                            self.var_yearofstudying.get()]
                break
        else:
            messagebox.showerror("Error", "Roll number not found.")
            return

        # Write the updated data back to the CSV file
        with open("student.csv", "w", newline='') as file:
            writer = csv.writer(file)
            writer.writerows(self.course_data)

        messagebox.showinfo("Success", "Student details updated successfully.")
        self.load_data()  # Refresh data displayed

    def delete_course(self):
        if not self.var_roll.get():
            messagebox.showwarning("Warning", "Please select a student to delete.")
            return

        # Remove from course data list
        for index, data in enumerate(self.course_data):
            if data[0] == self.var_roll.get():
                del self.course_data[index]
                break
        else:
            messagebox.showerror("Error", "Roll number not found.")
            return

        # Write the updated data back to the CSV file
        with open("student.csv", "w", newline='') as file:
            writer = csv.writer(file)
            writer.writerows(self.course_data)

        messagebox.showinfo("Success", "Student deleted successfully.")
        self.load_data()  # Refresh data displayed

    def search_course(self):
        # Clear existing data in the table
        for row in self.studenttable.get_children():
            self.studenttable.delete(row)

        search_term = self.var_searchstudentname.get().lower()
        filtered_data = [data for data in self.course_data if search_term in data[1].lower()]

        for index, data in enumerate(filtered_data):
            self.studenttable.insert("", index, values=(index + 1, *data))

    def load_data(self):
        # Clear existing data in the table
        for row in self.studenttable.get_children():
            self.studenttable.delete(row)

        for index, data in enumerate(self.course_data):
            self.studenttable.insert("", index, values=(index + 1, *data))

    def clear_fields(self):
        self.var_roll.set("")
        self.var_studentname.set("")
        self.var_yearofstudying.set("")
        self.var_enrollmentnumber.set("")
        self.var_email.set("")
        self.var_contact.set("")
        self.var_gender.set("")
        self.var_address.set("")
        self.var_dob.set("")
        self.var_searchstudentname.set("")

    def select_student(self, event):
        selected_item = self.studenttable.focus()
        student_details = self.studenttable.item(selected_item, "values")

        # Populate the fields with the selected student's details
        if student_details:
            self.var_roll.set(student_details[1])  # Roll Number
            self.var_studentname.set(student_details[2])  # Student Name
            self.var_enrollmentnumber.set(student_details[3])  # Enrollment Number
            self.var_email.set(student_details[4])  # Email
            self.var_contact.set(student_details[5])  # Contact No.
            self.var_gender.set(student_details[6])  # Gender
            self.var_dob.set(student_details[7])  # DOB
            self.var_address.set(student_details[8])  # Address
            self.var_yearofstudying.set(student_details[0])  # Year of studying or Sr. No.

# Create the Tkinter root window
if __name__ == "__main__":
    root = Tk()
    app = StudentClass(root)
    root.mainloop()
