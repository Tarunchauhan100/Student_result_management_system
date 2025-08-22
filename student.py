from tkinter import *
from tkinter import ttk, messagebox
import sqlite3
import re # Import regular expression module for email validation
from create_db import create_tables # Import the function to create the database and tables

class StudentClass:
    def __init__(self, root):
        self.root = root
        self.root.title("Manage Student Details")
        self.root.geometry("1400x700+80+50")
        self.root.config(bg="white")

        # Title label - center aligned
        title = Label(self.root, text="Manage Student Details", font=("goudy old style", 30, "bold"), bg="#033054", fg="white")
        title.place(relx=0.5, y=0, anchor="n", relwidth=1, height=60)

        # Variables
        self.var_rollno = StringVar()
        self.var_name = StringVar()
        self.var_email = StringVar()
        self.var_gender = StringVar(value="Male") # Default value
        self.var_dob = StringVar()
        self.var_contact = StringVar()
        self.var_admission_date = StringVar()
        self.var_course = StringVar() # No default value here, let the combobox set it
        self.var_state = StringVar()
        self.var_city = StringVar()
        self.var_pincode = StringVar()

        self.var_search = StringVar() # For search by roll number

        # Search frame
        search_frame = LabelFrame(self.root, text="Search Student", font=("goudy old style", 15, "bold"), bg="white")
        search_frame.place(x=750, y=70, width=620, height=80)

        lbl_search_rollno = Label(search_frame, text="Roll No.", font=("goudy old style", 15, "bold"), bg="white").place(x=10, y=20)
        txt_search_rollno = Entry(search_frame, textvariable=self.var_search, font=("goudy old style", 15, "bold"), bg="lightyellow").place(x=100, y=20, width=200)
        btn_search = Button(search_frame, text="Search", font=("goudy old style", 15, "bold"), bg="#033054", fg="white", cursor="hand2", command=self.search).place(x=310, y=15, width=100, height=40)
        btn_show_all = Button(search_frame, text="Show All", font=("goudy old style", 15, "bold"), bg="#607d8b", fg="white", cursor="hand2", command=self.show).place(x=420, y=15, width=100, height=40)


        # Student details form
        details_frame = LabelFrame(self.root, text="Student Information", font=("goudy old style", 15, "bold"), bg="white")
        details_frame.place(x=10, y=70, width=730, height=600)

        # Row 1: Roll No, Name
        lbl_rollno = Label(details_frame, text="Roll No.", font=("goudy old style", 15, "bold"), bg="white").place(x=10, y=20)
        txt_rollno = Entry(details_frame, textvariable=self.var_rollno, font=("goudy old style", 15, "bold"), bg="lightyellow").place(x=150, y=20, width=200)

        lbl_name = Label(details_frame, text="Name", font=("goudy old style", 15, "bold"), bg="white").place(x=380, y=20)
        txt_name = Entry(details_frame, textvariable=self.var_name, font=("goudy old style", 15, "bold"), bg="lightyellow").place(x=520, y=20, width=200)

        # Row 2: Email, Gender
        lbl_email = Label(details_frame, text="Email", font=("goudy old style", 15, "bold"), bg="white").place(x=10, y=70)
        txt_email = Entry(details_frame, textvariable=self.var_email, font=("goudy old style", 15, "bold"), bg="lightyellow").place(x=150, y=70, width=200)

        lbl_gender = Label(details_frame, text="Gender", font=("goudy old style", 15, "bold"), bg="white").place(x=380, y=70)
        cmb_gender = ttk.Combobox(details_frame, textvariable=self.var_gender, values=("Male", "Female", "Other"), font=("goudy old style", 15), state='readonly')
        cmb_gender.place(x=520, y=70, width=200)
        cmb_gender.set("Male")

        # Row 3: DOB, Contact
        lbl_dob = Label(details_frame, text="D.O.B", font=("goudy old style", 15, "bold"), bg="white").place(x=10, y=120)
        txt_dob = Entry(details_frame, textvariable=self.var_dob, font=("goudy old style", 15, "bold"), bg="lightyellow").place(x=150, y=120, width=200) # Suggest adding a date picker or format hint

        lbl_contact = Label(details_frame, text="Contact", font=("goudy old style", 15, "bold"), bg="white").place(x=380, y=120)
        txt_contact = Entry(details_frame, textvariable=self.var_contact, font=("goudy old style", 15, "bold"), bg="lightyellow").place(x=520, y=120, width=200)

        # Row 4: Admission Date, Course
        lbl_admission_date = Label(details_frame, text="Admission Date", font=("goudy old style", 15, "bold"), bg="white").place(x=10, y=170)
        txt_admission_date = Entry(details_frame, textvariable=self.var_admission_date, font=("goudy old style", 15, "bold"), bg="lightyellow").place(x=150, y=170, width=200)

        lbl_course = Label(details_frame, text="Course", font=("goudy old style", 15, "bold"), bg="white").place(x=380, y=170)
        
        # Hardcoded list of courses
        self.course_list = ["BSC (CS)", "BBA", "BCA", "BCOM", "Others"] 
        cmb_course = ttk.Combobox(details_frame, textvariable=self.var_course, values=self.course_list, font=("goudy old style", 15), state='readonly')
        cmb_course.place(x=520, y=170, width=200)
        cmb_course.set("Select Course") # Default placeholder
        if self.course_list: # If there are courses, set the first one as default
            cmb_course.set(self.course_list[0]) # This will set "BSC (CS)" as default


        # Row 5: State, City, Pincode
        lbl_state = Label(details_frame, text="State", font=("goudy old style", 15, "bold"), bg="white").place(x=10, y=220)
        txt_state = Entry(details_frame, textvariable=self.var_state, font=("goudy old style", 15, "bold"), bg="lightyellow").place(x=150, y=220, width=200)

        lbl_city = Label(details_frame, text="City", font=("goudy old style", 15, "bold"), bg="white").place(x=380, y=220)
        txt_city = Entry(details_frame, textvariable=self.var_city, font=("goudy old style", 15, "bold"), bg="lightyellow").place(x=520, y=220, width=200)

        lbl_pincode = Label(details_frame, text="Pincode", font=("goudy old style", 15, "bold"), bg="white").place(x=10, y=270)
        txt_pincode = Entry(details_frame, textvariable=self.var_pincode, font=("goudy old style", 15, "bold"), bg="lightyellow").place(x=150, y=270, width=200)

        # Address
        lbl_address = Label(details_frame, text="Address", font=("goudy old style", 15, "bold"), bg="white").place(x=10, y=320)
        self.txt_address = Text(details_frame, font=("goudy old style", 15, "bold"), bg="lightyellow")
        self.txt_address.place(x=150, y=320, width=570, height=100)

        # Buttons
        btn_add = Button(details_frame, text="Save", font=("goudy old style", 15, "bold"), bg="#2196f3", fg="white", cursor="hand2", command=self.add).place(x=10, y=450, width=100, height=40)
        btn_update = Button(details_frame, text="Update", font=("goudy old style", 15, "bold"), bg="#4CAF50", fg="white", cursor="hand2", command=self.update).place(x=120, y=450, width=100, height=40)
        btn_delete = Button(details_frame, text="Delete", font=("goudy old style", 15, "bold"), bg="#f44336", fg="white", cursor="hand2", command=self.delete).place(x=230, y=450, width=100, height=40)
        btn_clear = Button(details_frame, text="Clear", font=("goudy old style", 15, "bold"), bg="#607d8b", fg="white", cursor="hand2", command=self.clear).place(x=340, y=450, width=100, height=40)


        # Student Table
        self.S_Frame = Frame(self.root, bd=2, relief=RIDGE)
        self.S_Frame.place(x=750, y=160, width=620, height=510)

        scrolly = Scrollbar(self.S_Frame, orient=VERTICAL)
        scrollx = Scrollbar(self.S_Frame, orient=HORIZONTAL)
        self.StudentTable = ttk.Treeview(self.S_Frame, columns=("rollno", "name", "email", "gender", "dob", "contact", "admission", "course", "state", "city", "pincode", "address"), xscrollcommand=scrollx.set, yscrollcommand=scrolly.set)
        scrollx.pack(side=BOTTOM, fill=X)
        scrolly.pack(side=RIGHT, fill=Y)
        scrollx.config(command=self.StudentTable.xview)
        scrolly.config(command=self.StudentTable.yview)

        self.StudentTable.heading("rollno", text="Roll No.")
        self.StudentTable.heading("name", text="Name")
        self.StudentTable.heading("email", text="Email")
        self.StudentTable.heading("gender", text="Gender")
        self.StudentTable.heading("dob", text="D.O.B")
        self.StudentTable.heading("contact", text="Contact")
        self.StudentTable.heading("admission", text="Admission")
        self.StudentTable.heading("course", text="Course")
        self.StudentTable.heading("state", text="State")
        self.StudentTable.heading("city", text="City")
        self.StudentTable.heading("pincode", text="Pincode")
        self.StudentTable.heading("address", text="Address")

        self.StudentTable["show"] = "headings"

        self.StudentTable.column("rollno", width=80)
        self.StudentTable.column("name", width=120)
        self.StudentTable.column("email", width=150)
        self.StudentTable.column("gender", width=80)
        self.StudentTable.column("dob", width=100)
        self.StudentTable.column("contact", width=100)
        self.StudentTable.column("admission", width=120)
        self.StudentTable.column("course", width=100)
        self.StudentTable.column("state", width=100)
        self.StudentTable.column("city", width=100)
        self.StudentTable.column("pincode", width=80)
        self.StudentTable.column("address", width=200)

        self.StudentTable.pack(fill=BOTH, expand=1)
        self.StudentTable.bind("<ButtonRelease-1>", self.get_data)
        self.show()

    # The get_course_list method is no longer needed as courses are hardcoded
    # def get_course_list(self):
    #     con = sqlite3.connect(database="data.db")
    #     cur = con.cursor()
    #     try:
    #         cur.execute("SELECT name FROM course") 
    #         courses = cur.fetchall()
    #         course_names = [course[0] for course in courses]
    #         return course_names
    #     except Exception as ex:
    #         messagebox.showerror("Error", f"Error fetching courses: {str(ex)}", parent=self.root)
    #         return []
    #     finally:
    #         con.close()

    def validate_inputs(self):
        if not self.var_rollno.get() or not self.var_name.get() or not self.var_email.get() \
                or not self.var_gender.get() or not self.var_contact.get() or not self.var_admission_date.get() \
                or self.var_course.get() == "Select Course" or not self.var_dob.get() \
                or not self.var_state.get() or not self.var_city.get() or not self.var_pincode.get() \
                or not self.txt_address.get("1.0", END).strip():
            messagebox.showerror("Error", "All fields are required!", parent=self.root)
            return False

        # Roll Number validation (e.g., numeric, unique check is done in add/update)
        if not self.var_rollno.get().isdigit():
            messagebox.showerror("Error", "Roll No. must be numeric.", parent=self.root)
            return False

        # Contact validation (numeric and possibly length)
        if not self.var_contact.get().isdigit() or len(self.var_contact.get()) != 10: # Example: 10 digits
            messagebox.showerror("Error", "Contact must be a 10-digit number.", parent=self.root)
            return False

        # Email validation (basic regex)
        if not re.match(r"[^@]+@[^@]+\.[^@]+", self.var_email.get()):
            messagebox.showerror("Error", "Invalid email format.", parent=self.root)
            return False

        # Pincode validation (numeric and possibly length)
        if not self.var_pincode.get().isdigit() or len(self.var_pincode.get()) != 6: # Example: 6 digits
            messagebox.showerror("Error", "Pincode must be a 6-digit number.", parent=self.root)
            return False

        return True

    def add(self):
        if not self.validate_inputs():
            return

        con = sqlite3.connect("data.db")
        cur = con.cursor()
        try:
            cur.execute("SELECT * FROM students WHERE rollno=?", (self.var_rollno.get(),))
            row = cur.fetchone()
            if row is not None:
                messagebox.showerror("Error", "Student with this Roll No. already exists!", parent=self.root)
            else:
                cur.execute("INSERT INTO students (rollno, name, email, gender, dob, contact, admission_date, course, state, city, pincode, address) VALUES (?,?,?,?,?,?,?,?,?,?,?,?)",
                            (self.var_rollno.get(),
                             self.var_name.get(),
                             self.var_email.get(),
                             self.var_gender.get(),
                             self.var_dob.get(),
                             self.var_contact.get(),
                             self.var_admission_date.get(),
                             self.var_course.get(),
                             self.var_state.get(),
                             self.var_city.get(),
                             self.var_pincode.get(),
                             self.txt_address.get("1.0", END).strip()
                            ))
                con.commit()
                messagebox.showinfo("Success", "Student Added Successfully!", parent=self.root)
                self.show()
                self.clear()
        except Exception as ex:
            messagebox.showerror("Error", f"Error due to: {str(ex)}", parent=self.root)
        finally:
            con.close()

    def update(self):
        if not self.validate_inputs(): # Use validation for update too
            return

        con = sqlite3.connect("data.db")
        cur = con.cursor()
        try:
            cur.execute("SELECT * FROM students WHERE rollno=?", (self.var_rollno.get(),))
            row = cur.fetchone()
            if row is None:
                messagebox.showerror("Error", "Roll No. does not exist, please select from list", parent=self.root)
            else:
                cur.execute("UPDATE students SET name=?, email=?, gender=?, dob=?, contact=?, admission_date=?, course=?, state=?, city=?, pincode=?, address=? WHERE rollno=?",
                            (self.var_name.get(),
                             self.var_email.get(),
                             self.var_gender.get(),
                             self.var_dob.get(),
                             self.var_contact.get(),
                             self.var_admission_date.get(),
                             self.var_course.get(),
                             self.var_state.get(),
                             self.var_city.get(),
                             self.var_pincode.get(),
                             self.txt_address.get("1.0", END).strip(),
                             self.var_rollno.get()
                            ))
                con.commit()
                messagebox.showinfo("Success", "Student Updated Successfully!", parent=self.root)
                self.show()
                self.clear()
        except Exception as ex:
            messagebox.showerror("Error", f"Error due to: {str(ex)}", parent=self.root)
        finally:
            con.close()

    def show(self):
        con = sqlite3.connect("data.db")
        cur = con.cursor()
        try:
            cur.execute("SELECT rollno, name, email, gender, dob, contact, admission_date, course, state, city, pincode, address FROM students") # Select all columns
            rows = cur.fetchall()
            self.StudentTable.delete(*self.StudentTable.get_children())
            for row in rows:
                self.StudentTable.insert('', END, values=row)
        except Exception as ex:
            messagebox.showerror("Error", f"Error due to: {str(ex)}", parent=self.root)
        finally:
            con.close()

    def get_data(self, ev):
        r = self.StudentTable.focus()
        content = self.StudentTable.item(r)
        row = content["values"]
        self.var_rollno.set(row[0])
        self.var_name.set(row[1])
        self.var_email.set(row[2])
        self.var_gender.set(row[3])
        self.var_dob.set(row[4])
        self.var_contact.set(row[5])
        self.var_admission_date.set(row[6])
        self.var_course.set(row[7])
        self.var_state.set(row[8])
        self.var_city.set(row[9])
        self.var_pincode.set(row[10])
        self.txt_address.delete('1.0', END)
        self.txt_address.insert(END, row[11])

    def delete(self):
        if not self.var_rollno.get():
            messagebox.showerror("Error", "Roll No. is required for deletion!", parent=self.root)
            return

        con = sqlite3.connect("data.db")
        cur = con.cursor()
        try:
            cur.execute("SELECT * FROM students WHERE rollno=?", (self.var_rollno.get(),))
            row = cur.fetchone()
            if row is None:
                messagebox.showerror("Error", "Roll No. does not exist!", parent=self.root)
            else:
                op = messagebox.askyesno("Confirm Deletion", "Do you really want to delete this Student's record?", parent=self.root)
                if op == True:
                    cur.execute("DELETE FROM students WHERE rollno=?", (self.var_rollno.get(),))
                    con.commit()
                    messagebox.showinfo("Success", "Record deleted successfully", parent=self.root)
                    self.show()
                    self.clear()
        except Exception as ex:
            messagebox.showerror("Error", f"Error due to: {str(ex)}", parent=self.root)
        finally:
            con.close()

    def clear(self):
        self.var_rollno.set("")
        self.var_name.set("")
        self.var_email.set("")
        self.var_gender.set("Male")
        self.var_dob.set("")
        self.var_contact.set("")
        self.var_admission_date.set("")
        self.var_course.set("Select Course") # Reset to placeholder
        self.var_state.set("")
        self.var_city.set("")
        self.var_pincode.set("")
        self.txt_address.delete('1.0', END)
        self.var_search.set("")
        self.show() # Refresh the table to show all records

    def search(self):
        con = sqlite3.connect("data.db")
        cur = con.cursor()
        try:
            if not self.var_search.get():
                self.show() # If search bar is empty, show all
                return

            search_term = '%' + self.var_search.get() + '%'
            cur.execute("SELECT rollno, name, email, gender, dob, contact, admission_date, course, state, city, pincode, address FROM students WHERE rollno LIKE ? OR name LIKE ? OR contact LIKE ? OR email LIKE ?",
                        (search_term, search_term, search_term, search_term)) # Search by rollno, name, contact, email
            rows = cur.fetchall()
            self.StudentTable.delete(*self.StudentTable.get_children())
            if len(rows) != 0:
                for row in rows:
                    self.StudentTable.insert('', END, values=row)
            else:
                messagebox.showinfo("No Results", "No matching students found.", parent=self.root)
        except Exception as ex:
            messagebox.showerror("Error", f"Error due to: {str(ex)}", parent=self.root)
        finally:
            con.close()


if __name__ == "__main__":
    # Ensure database and tables are created
    try:
        create_tables() # This line is now uncommented to ensure tables are created
    except Exception as e:
        messagebox.showerror("Database Error", f"Failed to create database tables. Please ensure 'create_db.py' is in the same directory and runnable. Error: {e}")
        exit() # Exit if database creation fails

    root = Tk()
    obj = StudentClass(root)
    root.mainloop()