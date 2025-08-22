from tkinter import *
from PIL import Image, ImageTk
from tkinter import ttk, messagebox
import sqlite3
import os # Import os for checking database file existence

# Remove the create_db() function from here, as it's handled by create_db.py
# If you want to ensure the table exists when course.py is run standalone,
# you could call create_tables() from create_db.py, but it's better to
# have create_db.py as the primary setup script.

class CourseClass:
    def __init__(self, root):
        self.root = root
        self.root.title("Student Result Management System")
        self.root.geometry("1400x700+80+50")
        self.root.config(bg="white")
        self.root.focus_force()

        # Title
        title = Label(self.root, text="Course Details", font=("goudy old style", 30, "bold"), bg="#033054", fg="white")
        title.place(x=0, y=0, relwidth=1, height=60)

        # Variables
        self.var_course = StringVar()
        self.var_name = StringVar()
        self.var_duration = StringVar()
        self.var_charges = StringVar()
        self.var_search_course = StringVar()
        self.var_search_name = StringVar()

        # Labels and Entries - Input Frame
        self.course_frame = LabelFrame(self.root, text="Course Details", font=("goudy old style", 15, "bold"), bg="white")
        self.course_frame.place(x=10, y=70, width=500, height=600)

        # Course
        lbl_course_name = Label(self.course_frame, text="Course Name", font=("goudy old style", 15, "bold"), bg="white").place(x=10, y=20)
        txt_course_name = Entry(self.course_frame, textvariable=self.var_course, font=("goudy old style", 15, "bold"), bg="lightyellow").place(x=150, y=20, width=320)

        # Course ID/Primary Key (Name is used as PK, let's clarify this)
        lbl_name = Label(self.course_frame, text="Course ID (Name)", font=("goudy old style", 15, "bold"), bg="white").place(x=10, y=70)
        txt_name = Entry(self.course_frame, textvariable=self.var_name, font=("goudy old style", 15, "bold"), bg="lightyellow").place(x=150, y=70, width=320)

        # Duration
        lbl_duration = Label(self.course_frame, text="Duration", font=("goudy old style", 15, "bold"), bg="white").place(x=10, y=120)
        txt_duration = Entry(self.course_frame, textvariable=self.var_duration, font=("goudy old style", 15, "bold"), bg="lightyellow").place(x=150, y=120, width=320)

        # Charges
        lbl_charges = Label(self.course_frame, text="Charges", font=("goudy old style", 15, "bold"), bg="white").place(x=10, y=170)
        txt_charges = Entry(self.course_frame, textvariable=self.var_charges, font=("goudy old style", 15, "bold"), bg="lightyellow").place(x=150, y=170, width=320)

        # Description
        lbl_description = Label(self.course_frame, text="Description", font=("goudy old style", 15, "bold"), bg="white").place(x=10, y=220)
        self.txt_description = Text(self.course_frame, font=("goudy old style", 15, "bold"), bg="lightyellow")
        self.txt_description.place(x=150, y=220, width=320, height=150)

        # Buttons
        btn_add = Button(self.course_frame, text="Save", font=("goudy old style", 15, "bold"), bg="#2196f3", fg="white", cursor="hand2", command=self.add).place(x=10, y=400, width=100, height=40)
        btn_update = Button(self.course_frame, text="Update", font=("goudy old style", 15, "bold"), bg="#4CAF50", fg="white", cursor="hand2", command=self.update).place(x=120, y=400, width=100, height=40)
        btn_delete = Button(self.course_frame, text="Delete", font=("goudy old style", 15, "bold"), bg="#f44336", fg="white", cursor="hand2", command=self.delete).place(x=230, y=400, width=100, height=40)
        btn_clear = Button(self.course_frame, text="Clear", font=("goudy old style", 15, "bold"), bg="#607d8b", fg="white", cursor="hand2", command=self.clear).place(x=340, y=400, width=100, height=40)

        # Search Panel
        self.search_frame = LabelFrame(self.root, text="Search Course", font=("goudy old style", 15, "bold"), bg="white")
        self.search_frame.place(x=520, y=70, width=860, height=80)

        lbl_search_course = Label(self.search_frame, text="Course Name", font=("goudy old style", 15, "bold"), bg="white").place(x=10, y=20)
        txt_search_course = Entry(self.search_frame, textvariable=self.var_search_course, font=("goudy old style", 15, "bold"), bg="lightyellow").place(x=150, y=20, width=200)

        lbl_search_name = Label(self.search_frame, text="Course ID (Name)", font=("goudy old style", 15, "bold"), bg="white").place(x=360, y=20)
        txt_search_name = Entry(self.search_frame, textvariable=self.var_search_name, font=("goudy old style", 15, "bold"), bg="lightyellow").place(x=540, y=20, width=200)

        btn_search = Button(self.search_frame, text="Search", font=("goudy old style", 15, "bold"), bg="#033054", fg="white", cursor="hand2", command=self.search).place(x=750, y=15, width=100, height=40)

        # Content - Course Table
        self.C_Frame = Frame(self.root, bd=2, relief=RIDGE)
        self.C_Frame.place(x=520, y=160, width=860, height=510)

        scrolly = Scrollbar(self.C_Frame, orient=VERTICAL)
        scrollx = Scrollbar(self.C_Frame, orient=HORIZONTAL)
        self.CourseTable = ttk.Treeview(self.C_Frame, columns=("course", "name", "duration", "charges", "description"), xscrollcommand=scrollx.set, yscrollcommand=scrolly.set)
        scrollx.pack(side=BOTTOM, fill=X)
        scrolly.pack(side=RIGHT, fill=Y)
        scrollx.config(command=self.CourseTable.xview)
        scrolly.config(command=self.CourseTable.yview)

        self.CourseTable.heading("course", text="Course")
        self.CourseTable.heading("name", text="Course ID (Name)")
        self.CourseTable.heading("duration", text="Duration")
        self.CourseTable.heading("charges", text="Charges")
        self.CourseTable.heading("description", text="Description")
        self.CourseTable["show"] = "headings"

        self.CourseTable.column("course", width=100)
        self.CourseTable.column("name", width=150)
        self.CourseTable.column("duration", width=100)
        self.CourseTable.column("charges", width=100)
        self.CourseTable.column("description", width=250)

        self.CourseTable.pack(fill=BOTH, expand=1)
        self.CourseTable.bind("<ButtonRelease-1>", self.get_data)
        self.show()

    def add(self):
        con = sqlite3.connect(database="data.db")
        cur = con.cursor()
        try:
            if self.var_name.get() == "" or self.var_course.get() == "" or self.var_duration.get() == "" or self.var_charges.get() == "":
                messagebox.showerror("Error", "All fields are required", parent=self.root)
            else:
                # Validate charges are numeric
                try:
                    float(self.var_charges.get())
                except ValueError:
                    messagebox.showerror("Error", "Charges must be a valid number", parent=self.root)
                    return

                cur.execute("SELECT * FROM course WHERE name=?", (self.var_name.get(),))
                row = cur.fetchone()
                if row is not None:
                    messagebox.showerror("Error", "Course ID (Name) already exists, please try another", parent=self.root)
                else:
                    cur.execute("INSERT INTO course (course, name, duration, charges, description) VALUES (?,?,?,?,?)",
                                (self.var_course.get(),
                                 self.var_name.get(),
                                 self.var_duration.get(),
                                 self.var_charges.get(),
                                 self.txt_description.get("1.0", END).strip()
                                ))
                    con.commit()
                    messagebox.showinfo("Success", "Course added successfully", parent=self.root)
                    self.show()
                    self.clear()
        except Exception as ex:
            messagebox.showerror("Error", f"Error due to {str(ex)}", parent=self.root)
        finally:
            con.close()

    def update(self):
        con = sqlite3.connect(database="data.db")
        cur = con.cursor()
        try:
            if self.var_name.get() == "" or self.var_course.get() == "" or self.var_duration.get() == "" or self.var_charges.get() == "":
                messagebox.showerror("Error", "All fields are required", parent=self.root)
            else:
                # Validate charges are numeric
                try:
                    float(self.var_charges.get())
                except ValueError:
                    messagebox.showerror("Error", "Charges must be a valid number", parent=self.root)
                    return

                cur.execute("SELECT * FROM course WHERE name=?", (self.var_name.get(),))
                row = cur.fetchone()
                if row is None:
                    messagebox.showerror("Error", "Course ID (Name) does not exist, please select from list", parent=self.root)
                else:
                    cur.execute("UPDATE course SET course=?, duration=?, charges=?, description=? WHERE name=?",
                                (self.var_course.get(),
                                 self.var_duration.get(),
                                 self.var_charges.get(),
                                 self.txt_description.get("1.0", END).strip(),
                                 self.var_name.get()
                                ))
                    con.commit()
                    messagebox.showinfo("Success", "Course updated successfully", parent=self.root)
                    self.show()
                    self.clear()
        except Exception as ex:
            messagebox.showerror("Error", f"Error due to {str(ex)}", parent=self.root)
        finally:
            con.close()

    def show(self):
        con = sqlite3.connect(database="data.db")
        cur = con.cursor()
        try:
            cur.execute("SELECT * FROM course")
            rows = cur.fetchall()
            self.CourseTable.delete(*self.CourseTable.get_children())
            for row in rows:
                self.CourseTable.insert('', END, values=row)
        except Exception as ex:
            messagebox.showerror("Error", f"Error due to {str(ex)}", parent=self.root)
        finally:
            con.close()

    def get_data(self, ev):
        r = self.CourseTable.focus()
        content = self.CourseTable.item(r)
        row = content["values"]
        self.var_course.set(row[0])
        self.var_name.set(row[1])
        self.var_duration.set(row[2])
        self.var_charges.set(row[3])
        self.txt_description.delete("1.0", END)
        self.txt_description.insert(END, row[4])

    def delete(self):
        con = sqlite3.connect(database="data.db")
        cur = con.cursor()
        try:
            if self.var_name.get() == "":
                messagebox.showerror("Error", "Course ID (Name) is required for deletion", parent=self.root)
            else:
                cur.execute("SELECT * FROM course WHERE name=?", (self.var_name.get(),))
                row = cur.fetchone()
                if row is None:
                    messagebox.showerror("Error", "Course ID (Name) does not exist", parent=self.root)
                else:
                    op = messagebox.askyesno("Confirm", "Do you really want to delete this Course?", parent=self.root)
                    if op == True:
                        cur.execute("DELETE FROM course WHERE name=?", (self.var_name.get(),))
                        con.commit()
                        messagebox.showinfo("Delete", "Course Deleted Successfully", parent=self.root)
                        self.show()
                        self.clear()
        except Exception as ex:
            messagebox.showerror("Error", f"Error due to {str(ex)}", parent=self.root)
        finally:
            con.close()

    def clear(self):
        self.var_course.set("")
        self.var_name.set("")
        self.var_duration.set("")
        self.var_charges.set("")
        self.txt_description.delete("1.0", END)
        self.var_search_course.set("")
        self.var_search_name.set("")
        self.show() # Refresh the table to show all records after clearing search

    def search(self):
        con = sqlite3.connect(database="data.db")
        cur = con.cursor()
        try:
            # Handle empty search fields: if both are empty, show all
            if not self.var_search_course.get() and not self.var_search_name.get():
                self.show()
                return

            course_search = '%' + self.var_search_course.get() + '%'
            name_search = '%' + self.var_search_name.get() + '%'
            
            # Construct query dynamically based on which fields are provided
            if self.var_search_course.get() and self.var_search_name.get():
                cur.execute("SELECT * FROM course WHERE course LIKE ? AND name LIKE ?", (course_search, name_search))
            elif self.var_search_course.get():
                cur.execute("SELECT * FROM course WHERE course LIKE ?", (course_search,))
            elif self.var_search_name.get():
                cur.execute("SELECT * FROM course WHERE name LIKE ?", (name_search,))
            else: # This case should be handled by the initial check, but for robustness
                self.show()
                return

            rows = cur.fetchall()
            self.CourseTable.delete(*self.CourseTable.get_children())
            if len(rows) > 0:
                for row in rows:
                    self.CourseTable.insert('', END, values=row)
            else:
                messagebox.showinfo("No Results", "No matching courses found.", parent=self.root)

        except Exception as ex:
            messagebox.showerror("Error", f"Error due to {str(ex)}", parent=self.root)
        finally:
            con.close()


if __name__ == "__main__":
    root = Tk()
    obj = CourseClass(root)
    root.mainloop()