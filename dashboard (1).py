from tkinter import *
from tkinter import messagebox
from course import CourseClass  
from student_info import StudentClass 
from result import ResultClass
from report import ReportClass


class LoginPage:
    def __init__(self, root):
        self.root = root
        self.root.title("Login Page")
        self.root.geometry("1380x750+0+0")
        self.root.config(bg="#f0f0f0")

        # Title
        title = Label(self.root, text="LOGIN", font=("Arial", 24, "bold"), bg="#003366", fg="white")
        title.pack(pady=20)

        # Username and Password Labels and Entries
        self.username_label = Label(self.root, text="Username", font=("Arial", 14), bg="#f0f0f0")
        self.username_label.pack(pady=10)
        self.username_entry = Entry(self.root, font=("Arial", 14))
        self.username_entry.pack(pady=10)

        self.password_label = Label(self.root, text="Password", font=("Arial", 14), bg="#f0f0f0")
        self.password_label.pack(pady=10)
        self.password_entry = Entry(self.root, show='*', font=("Arial", 14))
        self.password_entry.pack(pady=10)

        # Login Button
        login_button = Button(self.root, text="LOGIN", font=("Arial", 16, "bold"), bg="#0055a5", fg="white", command=self.login)
        login_button.pack(pady=20)

        # Register Button
        register_button = Button(self.root, text="REGISTER", font=("Arial", 16, "bold"), bg="#0055a5", fg="white", command=self.open_registration)
        register_button.pack(pady=10)

        #  store user credentials
        self.user_credentials = {}

    def login(self):
        username = self.username_entry.get()
        password = self.password_entry.get()

        # Check if username and password are correct
        if username in self.user_credentials and self.user_credentials[username] == password:
            messagebox.showinfo("Success", "You have logged in successfully!")
            self.root.destroy()  # Close the login window
            self.open_dashboard()
        else:
            messagebox.showerror("Error", "Invalid Username or Password")

    def open_registration(self):
        registration_window = Toplevel(self.root)
        RegistrationPage(registration_window, self.user_credentials)  # Pass the credentials dictionary

    def open_dashboard(self):
        root = Tk()
        app = MARKSHEET(root)  # Open the dashboard
        root.mainloop()


class RegistrationPage:
    def __init__(self, root, user_credentials):
        self.root = root
        self.root.title("Register")
        self.root.geometry("400x300")
        self.root.config(bg="#f0f0f0")

        self.user_credentials = user_credentials  # Reference to the shared credentials

        # Title
        title = Label(self.root, text="REGISTER", font=("Arial", 24, "bold"), bg="#003366", fg="white")
        title.pack(pady=20)

        # Username and Password Labels and Entries
        self.username_label = Label(self.root, text="Username", font=("Arial", 14), bg="#f0f0f0")
        self.username_label.pack(pady=10)
        self.username_entry = Entry(self.root, font=("Arial", 14))
        self.username_entry.pack(pady=10)

        self.password_label = Label(self.root, text="Password", font=("Arial", 14), bg="#f0f0f0")
        self.password_label.pack(pady=10)
        self.password_entry = Entry(self.root, show='*', font=("Arial", 14))
        self.password_entry.pack(pady=10)

        # Register Button
        register_button = Button(self.root, text="REGISTER", font=("Arial", 16, "bold"), bg="#0055a5", fg="white", command=self.register)
        register_button.pack(pady=20)

    def register(self):
        username = self.username_entry.get()
        password = self.password_entry.get()

        # Simple validation
        if username in self.user_credentials:
            messagebox.showerror("Error", "Username already exists!")
        elif username == "" or password == "":
            messagebox.showerror("Error", "Username and Password cannot be empty!")
        else:
            self.user_credentials[username] = password  # Store the new credentials
            messagebox.showinfo("Success", "Registration successful!")
            self.root.destroy()  # Close the registration window


class MARKSHEET:
    def __init__(self, root):
        self.root = root
        self.root.title("MARKS MANAGEMENT SYSTEM")
        self.root.geometry("1350x750+10+10")
        self.root.config(bg="#f0f0f0")

        # Title
        title = Label(self.root, text="MARKS MANAGEMENT SYSTEM", font=("Arial", 24, "bold"), bg="#003366", fg="white")
        title.place(x=0, y=0, relwidth=1, height=60)

        # Menu Frame
        MFrame = Frame(self.root, bg="white")
        MFrame.place(x=20, y=80, height=600, width=800)

        # Create buttons
        self.create_buttons(MFrame)

        # Footer
        self.create_footer(MFrame)

    def create_buttons(self, MFrame):
        menu_style = {
            'font': ("Arial", 16, "bold"),
            'bg': "#0055a5",
            'fg': "white",
            'cursor': "hand2",
            'borderwidth': 2,
            'highlightthickness': 0
        }

        Button(MFrame, text="STUDENT INFO", **menu_style, command=self.add_student).grid(row=0, column=0, padx=20, pady=20, sticky="ew", ipadx=10, ipady=10)
        Button(MFrame, text="COURSES", **menu_style, command=self.add_course).grid(row=0, column=1, padx=20, pady=20, sticky="ew", ipadx=10, ipady=10)
        Button(MFrame, text="RESULT", **menu_style, command=self.add_result).grid(row=0, column=2, padx=20, pady=20, sticky="ew", ipadx=10, ipady=10)
        Button(MFrame, text="VIEW RESULT", **menu_style, command=self.add_report).grid(row=1, column=0, columnspan=3, padx=20, pady=20, sticky="ew", ipadx=10, ipady=10)

    def create_footer(self, MFrame):
        footer_frame = Frame(MFrame, bg="white")
        footer_frame.grid(row=2, column=0, columnspan=3, pady=20)

        Button(footer_frame, text="LOGOUT", command=self.logout, font=("Arial", 16, "bold"), bg="#0055a5", fg="white").pack(side=LEFT, padx=20)
        Button(footer_frame, text="EXIT", command=self.confirm_exit, font=("Arial", 16, "bold"), bg="#0055a5", fg="white").pack(side=LEFT, padx=20)

        footer = Label(self.root, text="MARKS MANAGEMENT SYSTEM", font=("Arial", 16), bg="#003366", fg="white")
        footer.pack(side=BOTTOM, fill=X)

    def confirm_exit(self):
        if messagebox.askyesno("Exit", "Do you really want to exit?"):
            self.root.quit()

    def logout(self):
        if messagebox.askyesno("Logout", "Do you really want to logout?"):
            self.root.quit()  
            self.open_login()  

    def open_login(self):
        login_root = Tk()
        LoginPage(login_root)  # Open the login page
        login_root.mainloop()

    def add_course(self):
        self.new_win = Toplevel(self.root)
        self.new_obj = CourseClass(self.new_win)
        self.new_win.grab_set()

    def add_student(self):
        self.new_win = Toplevel(self.root)
        self.new_obj = StudentClass(self.new_win)
        self.new_win.grab_set()

    def add_result(self):
        self.new_win = Toplevel(self.root)
        self.new_obj = ResultClass(self.new_win)
        self.new_win.grab_set()

    def add_report(self):
        self.new_win = Toplevel(self.root)
        self.new_obj = ReportClass(self.new_win)
        self.new_win.grab_set()


# Running the application
if __name__ == "__main__":
    root = Tk()
    login_app = LoginPage(root)
    root.mainloop()
