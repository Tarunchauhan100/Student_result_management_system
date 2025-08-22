from tkinter import *
from tkinter import messagebox
from PIL import Image, ImageTk  # pip install pillow
import os
import sqlite3

from course import CourseClass
from student import StudentClass
from result import resultClass
from view_result import viewresult

class App:
    def __init__(self, root):
        self.root = root
        self.root.title("Student Result Management System")
        self.root.attributes('-fullscreen', True)  # Make full screen for responsiveness
        self.root.config(bg="white")

        # icon of the window
        self.logo = None
        if os.path.exists("images/gniotlogo.png"):
            self.logo = ImageTk.PhotoImage(file="images/gniotlogo.png")

        # title
        title = Label(self.root, text="Student Result Management System", padx=20, compound=LEFT, image=self.logo,
                      font=("goudy old style", 20, "bold"), bg="#033054", fg="white")
        title.pack(fill=X)

        # menu
        M_Frame = Frame(self.root, bg="white")
        M_Frame.pack(fill=X, pady=5)

        buttons = [
            ("Course", self.add_course),
            ("Student", self.open_student),
            ("Result", self.add_result),
            ("View Result", self.open_view_result),
            ("Logout", self.logout),
            ("Exit", self.root.quit)
        ]

        for text, command in buttons:
            btn = Button(M_Frame, text=text, font=("times new roman", 12, "bold"), bg="#0b5377", fg="white",
                         cursor="hand2", command=command if command else lambda: None)
            btn.pack(side=LEFT, padx=5, ipadx=10, ipady=5, fill=X, expand=True)

        # content
        if os.path.exists("images/college.webp"):
            self.bg_img = Image.open("images/college.webp")
            screen_w = self.root.winfo_screenwidth()
            self.bg_img = self.bg_img.resize((screen_w, 400))
            self.bg_img = ImageTk.PhotoImage(self.bg_img)
            Label(self.root, image=self.bg_img).pack(fill=X, pady=10)

        # dashboard
        stats_frame = Frame(self.root, bg="white")
        stats_frame.pack(fill=X, pady=10)

        self.lbl_course = Label(stats_frame, text="Total Courses\n[ 0 ]", font=("times new roman", 16), bd=10,
                                relief=RIDGE, bg="#e43b06", fg="white")
        self.lbl_course.pack(side=LEFT, expand=True, fill=BOTH, padx=10)

        self.lbl_student = Label(stats_frame, text="Total Students\n[ 0 ]", font=("times new roman", 16), bd=10,
                                 relief=RIDGE, bg="#0676ad", fg="white")
        self.lbl_student.pack(side=LEFT, expand=True, fill=BOTH, padx=10)

        self.lbl_result = Label(stats_frame, text="Total Results\n[ 0 ]", font=("times new roman", 16), bd=10,
                                relief=RIDGE, bg="#038074", fg="white")
        self.lbl_result.pack(side=LEFT, expand=True, fill=BOTH, padx=10)

        # footer
        footer = Label(self.root,
                       text="SRMS - Student Result Management System | Contact Us: 9876543210",
                       font=("goudy old style", 10), bg="#262626", fg="white")
        footer.pack(side=BOTTOM, fill=X)

        self.update_dashboard()

    def add_course(self):
        self.new_win = Toplevel(self.root)
        self.new_obj = CourseClass(self.new_win)
        self.update_dashboard()  # Update dashboard after adding a course

    def open_student(self):
        self.new_win = Toplevel(self.root)
        self.new_obj = StudentClass(self.new_win)
        self.update_dashboard()  # Update dashboard after opening student window (assuming adding students)

    def add_result(self):
        self.new_win = Toplevel(self.root)
        self.new_obj = resultClass(self.new_win)
        self.update_dashboard()  # Update dashboard after adding a result

    def open_view_result(self):
        self.new_win = Toplevel(self.root)
        self.new_obj = viewresult(self.new_win)
        self.update_dashboard()

  

   


    def logout(self):
        confirm = messagebox.askyesno("Logout", "Are you sure you want to logout?", parent=self.root)
        if confirm:
            self.root.destroy() # Close the main application window

    def update_dashboard(self):
        con = sqlite3.connect("data.db")
        cur = con.cursor()
        try:
            # Fetch total courses
            cur.execute("SELECT COUNT(*) FROM course")
            total_courses = cur.fetchone()[0]
            self.lbl_course.config(text=f"Total Courses\n[ {total_courses} ]")

            # Fetch total students
            cur.execute("SELECT COUNT(*) FROM students")
            total_students = cur.fetchone()[0]
            self.lbl_student.config(text=f"Total Students\n[ {total_students} ]")

            # Fetch total results
            cur.execute("SELECT COUNT(*) FROM result")
            total_results = cur.fetchone()[0]
            self.lbl_result.config(text=f"Total Results\n[ {total_results} ]")

        except Exception as ex:
            messagebox.showerror("Error", f"Error updating dashboard: {str(ex)}", parent=self.root)
        finally:
            con.close()

if __name__ == "__main__":
    root = Tk()
    obj = App(root)
    root.mainloop()