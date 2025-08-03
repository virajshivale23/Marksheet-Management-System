import csv
import os
from tkinter import *
from tkinter import ttk, messagebox

class CourseClass:
    def __init__(self, root):
        self.root = root
        self.root.title("Marksheet Management System")
        self.root.geometry("1380x750+0+0")
        self.root.config(bg="white")

        # Title
        title = Label(self.root, text="Student Course Details", font=("Bookman old style", 20, "bold"), bg="blue", fg="white")
        title.place(x=10, y=15, relwidth=1, height=40)

        # Variables
        self.var_coursecode = StringVar()
        self.var_coursename = StringVar()
        self.var_facultyname = StringVar()
        self.var_totalmodule = IntVar()
        self.var_searchcoursename = StringVar()  # Variable for search bar
        self.var_allcourses = StringVar()  # Variable to hold all courses

        # Course data list
        self.course_data = []

        # Load saved course data from file
        self.load_course_data()

        # Labels and Entry fields
        lbl_coursename = Label(self.root, text="Course Name:", font=("Arial", 15, "bold"), bg="white").place(x=10, y=140)
        lbl_coursecode = Label(self.root, text="Course ID:", font=("Arial", 15, "bold"), bg="white").place(x=10, y=80)
        lbl_facultyname = Label(self.root, text="Faculty Name:", font=("Arial", 15, "bold"), bg="white").place(x=10, y=200)
        lbl_totalmodules = Label(self.root, text="Total Modules:", font=("Arial", 15, "bold"), bg="white").place(x=10, y=260)

        # Entry fields
        self.txt_coursecode = Entry(self.root, textvariable=self.var_coursecode, font=("Arial", 15, "bold"), bg="lightyellow")
        self.txt_coursecode.place(x=200, y=80)
        self.txt_coursename = Entry(self.root, textvariable=self.var_coursename, font=("Arial", 15, "bold"), bg="lightyellow")
        self.txt_coursename.place(x=200, y=140)
        self.txt_facultyname = Entry(self.root, textvariable=self.var_facultyname, font=("Arial", 15, "bold"), bg="lightyellow")
        self.txt_facultyname.place(x=200, y=200)
        self.txt_totalmodules = Entry(self.root, textvariable=self.var_totalmodule, font=("Arial", 15, "bold"), bg="lightyellow")
        self.txt_totalmodules.place(x=200, y=260)

        # "All Courses" entry field
        lbl_allcourses = Label(self.root, text="Courses:", font=("Arial", 15, "bold"), bg="white").place(x=10, y=320)
        self.txt_allcourses = Entry(self.root, textvariable=self.var_allcourses, font=("Arial", 15, "bold"), bg="lightyellow", state="readonly")
        self.txt_allcourses.place(x=200, y=320, width=400, height= 150)

        



        # Search Bar
        lbl_searchcoursename = Label(self.root, text="Course Name:", font=("Arial", 15, "bold"), bg="white").place(x=820, y=80)
        self.txt_searchcoursename = Entry(self.root, textvariable=self.var_searchcoursename, font=("Arial", 15), bg="lightyellow")
        self.txt_searchcoursename.place(x=960, y=80, width=300)
        Button(self.root, text="Search", font=("Arial", 15), bg="green", fg="white", command=self.search_course).place(x=1260, y=80, width=100, height=30)

        # Buttons
        Button(self.root, text="Save", font=("Arial", 15), bg="#2196f3", fg="white", command=self.save_course).place(x=150, y=700, width=100, height=40)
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

        # Course table (with columns and tree view)
        self.coursetable = ttk.Treeview(self.C_Frame, columns=("Sr.No", "Course ID", "Course Name", "Faculty", "Modules"), 
                                        xscrollcommand=scrollx.set, yscrollcommand=scrolly.set)
        
        # Define column headings
        self.coursetable.heading("Sr.No", text="Sr.No")
        self.coursetable.heading("Course ID", text="Course ID")
        self.coursetable.heading("Course Name", text="Course Name")
        self.coursetable.heading("Faculty", text="Faculty")
        self.coursetable.heading("Modules", text="Modules")
        self.coursetable["show"] = "headings"  # Show headings

        # Define column widths
        self.coursetable.column("Sr.No", width=30)
        self.coursetable.column("Course ID", width=50)
        self.coursetable.column("Course Name", width=120)
        self.coursetable.column("Faculty", width=150)
        self.coursetable.column("Modules", width=40)
        
        # Pack the table
        self.coursetable.pack(fill=BOTH, expand=1)
        
        scrollx.config(command=self.coursetable.xview)
        scrolly.config(command=self.coursetable.yview)

        # Add a parent node for "All Courses"
        self.parent_node = self.coursetable.insert("", "end", text="All Courses", open=True)

        # Bind the row selection
        self.coursetable.bind("<ButtonRelease-1>", self.get_data)

        # Load the data into the table
        self.show_in_table()

    # Search course by name
    def search_course(self):
        search_term = self.var_searchcoursename.get().lower()
        self.coursetable.delete(*self.coursetable.get_children(self.parent_node))  # Clear table (children of the parent node)

        # Search through the course data
        found_courses = [course for course in self.course_data if search_term in course[1].lower()]

        # If matching courses are found, display them
        for i, course in enumerate(found_courses, start=1):
            self.coursetable.insert(self.parent_node, "end", values=(i, course[0], course[1], course[2], course[3]))

        if not found_courses:
            messagebox.showinfo("No results", f"No course found with the name '{search_term}'")

    # Save course data
    def save_course(self):
        if self.var_coursename.get() == "" or self.var_coursecode.get() == "":
            messagebox.showerror("Error", "Course Name and ID are required!")
        else:
            course = [self.var_coursecode.get(), self.var_coursename.get(), self.var_facultyname.get(), self.var_totalmodule.get()]
            self.course_data.append(course)
            self.save_course_data()  # Save to file
            self.show_in_table()  # Refresh table
            self.update_all_courses_field()  # Update "All Courses" field
            self.clear_fields()  # Clear input fields
            messagebox.showinfo("Success", "Course added successfully!")

    # Save course data to CSV
    def save_course_data(self):
        with open("courses.csv", "w", newline="") as f:
            writer = csv.writer(f)
            writer.writerows(self.course_data)

    # Load course data from CSV
    def load_course_data(self):
        if os.path.exists("courses.csv"):
            with open("courses.csv", "r") as f:
                reader = csv.reader(f)
                self.course_data = list(reader)
            self.update_all_courses_field()  # Update "All Courses" field on load

    # Display data in the table
    def show_in_table(self):
        self.coursetable.delete(*self.coursetable.get_children(self.parent_node))  # Clear current data under "All Courses"
        for i, course in enumerate(self.course_data, start=1):
            self.coursetable.insert(self.parent_node, "end", values=(i, course[0], course[1], course[2], course[3]))

    # Get selected row data
    def get_data(self, ev):
        focused_row = self.coursetable.focus()
        content = self.coursetable.item(focused_row)
        row_data = content['values']

        if row_data:  # Check if row_data is not empty (parent node might be clicked)
            self.var_coursecode.set(row_data[1])
            self.var_coursename.set(row_data[2])
            self.var_facultyname.set(row_data[3])
            self.var_totalmodule.set(row_data[4])

    # Update course data
    def update_course(self):
        selected = self.coursetable.focus()
        values = self.coursetable.item(selected, 'values')
        if self.var_coursecode.get() == "" or self.var_coursename.get() == "":
            messagebox.showerror("Error", "Select a course to update!")
        else:
            for i in range(len(self.course_data)):
                if self.course_data[i][0] == values[1]:
                    self.course_data[i] = [self.var_coursecode.get(), self.var_coursename.get(), self.var_facultyname.get(), self.var_totalmodule.get()]
                    break

            self.save_course_data()  # Save updated data
            self.show_in_table()  # Refresh table
            self.update_all_courses_field()  # Update "All Courses" field
            self.clear_fields()  # Clear fields
            messagebox.showinfo("Success", "Course updated successfully!")

    # Delete course
    def delete_course(self):
        selected = self.coursetable.focus()
        values = self.coursetable.item(selected, 'values')
        if self.var_coursecode.get() == "":
            messagebox.showerror("Error", "Select a course to delete!")
        else:
            self.course_data = [course for course in self.course_data if course[0] != values[1]]
            self.save_course_data()  # Save updated data
            self.show_in_table()  # Refresh table
            self.update_all_courses_field()  # Update "All Courses" field
            self.clear_fields()  # Clear fields
            messagebox.showinfo("Success", "Course deleted successfully!")

    # Clear input fields
    def clear_fields(self):
        self.var_coursecode.set("")
        self.var_coursename.set("")
        self.var_facultyname.set("")
        self.var_totalmodule.set("")

    # Update the "All Courses" field with all course names
    def update_all_courses_field(self):
        course_names = [course[1] for course in self.course_data]
        self.var_allcourses.set(", ".join(course_names))


# Run the GUI application
if __name__ == "__main__":
    root = Tk()
    obj = CourseClass(root)
    root.mainloop()





