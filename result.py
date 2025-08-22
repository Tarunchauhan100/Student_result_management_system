from tkinter import *
from tkinter import ttk, messagebox
import sqlite3

# Database setup for results
def create_db():
    """
    Creates or connects to the SQLite database 'data.db'.
    It first drops the 'result' table if it exists to ensure a clean schema
    with exactly 11 columns, then recreates it.
    """
    con = sqlite3.connect("data.db")
    cur = con.cursor()
    cur.execute("DROP TABLE IF EXISTS result")  # Delete old table if exists (use with caution in production!)
    cur.execute("""
        CREATE TABLE IF NOT EXISTS result (
            course TEXT,
            name TEXT,
            rollno TEXT PRIMARY KEY,
            subject1 INTEGER,
            subject2 INTEGER,
            subject3 INTEGER,
            subject4 INTEGER,
            subject5 INTEGER,
            subject6 INTEGER,
            obtained_marks INTEGER,
            total_marks INTEGER
        )
    """)
    con.commit()
    con.close()

class resultClass:
    """
    A Tkinter application for managing student results.
    Allows adding, updating, deleting, and viewing student result records
    in an SQLite database.
    """
    def __init__(self, root):
        """
        Initializes the Tkinter window and sets up the UI elements
        for result management.
        """
        self.root = root
        self.root.title("Student Result Management System")
        self.root.geometry("1150x600")
        self.root.config(bg="white")

        # Heading Label
        Label(self.root, text="Student Result Upload", font=("times new roman", 25, "bold"), bg="orange", fg="black").pack(pady=10, fill=X)

        # Variables to hold form data
        self.var_course = StringVar()
        self.var_name = StringVar()
        self.var_rollno = StringVar()
        self.var_subject1 = IntVar()
        self.var_subject2 = IntVar()
        self.var_subject3 = IntVar()
        self.var_subject4 = IntVar()
        self.var_subject5 = IntVar()
        self.var_subject6 = IntVar()
        self.var_obtained = IntVar()
        self.var_total = IntVar()

        # Labels and Entry fields for data input
        start_y_form = 70
        labels = ["Course", "Name", "Roll No", "Subject 1", "Subject 2", "Subject 3", "Subject 4", "Subject 5", "Subject 6", "Obtained Marks", "Total Marks"]
        variables = [self.var_course, self.var_name, self.var_rollno, self.var_subject1, self.var_subject2, self.var_subject3,
                     self.var_subject4, self.var_subject5, self.var_subject6, self.var_obtained, self.var_total]

        for i in range(len(labels)):
            Label(self.root, text=labels[i], font=("times new roman", 15), bg="white").place(x=10, y=start_y_form + i*35)
            Entry(self.root, textvariable=variables[i], font=("times new roman", 15), bg="lightyellow").place(x=200, y=start_y_form + i*35, width=300)

        # Action Buttons
        button_y = start_y_form + len(labels) * 35 + 20
        Button(self.root, text="Save", font=("times new roman", 15), bg="blue", fg="white", command=self.add).place(x=200, y=button_y)
        Button(self.root, text="Update", font=("times new roman", 15), bg="green", fg="white", command=self.update).place(x=310, y=button_y)
        Button(self.root, text="Delete", font=("times new roman", 15), bg="red", fg="white", command=self.delete).place(x=420, y=button_y)
        Button(self.root, text="Clear", font=("times new roman", 15), bg="gray", fg="white", command=self.clear).place(x=530, y=button_y)

        # Table Frame for displaying results
        table_frame_y = start_y_form
        table_frame = Frame(self.root, bd=2, relief=RIDGE)
        table_frame.place(x=620, y=table_frame_y, width=900, height=450)

        scroll_x = Scrollbar(table_frame, orient=HORIZONTAL)
        scroll_y = Scrollbar(table_frame, orient=VERTICAL)

        self.result_table = ttk.Treeview(table_frame, columns=("course", "name", "rollno", "subject1", "subject2", "subject3", "subject4", "subject5", "subject6", "obtained", "total"),
                                         xscrollcommand=scroll_x.set, yscrollcommand=scroll_y.set)

        scroll_x.pack(side=BOTTOM, fill=X)
        scroll_y.pack(side=RIGHT, fill=Y)
        scroll_x.config(command=self.result_table.xview)
        scroll_y.config(command=self.result_table.yview)

        for col in self.result_table["columns"]:
            self.result_table.heading(col, text=col.capitalize())
            self.result_table.column(col, width=80)

        self.result_table["show"] = "headings"
        self.result_table.pack(fill=BOTH, expand=1)
        self.result_table.bind("<ButtonRelease-1>", self.get_data)

        self.fetch_data() # Load existing data into the table on startup

    def add(self):
        """
        Adds a new student result record to the database.
        Checks for duplicate roll numbers.
        """
        con = sqlite3.connect("data.db")
        cur = con.cursor()
        try:
            if self.var_rollno.get() == "":
                messagebox.showerror("Error", "Roll No is required", parent=self.root)
            else:
                cur.execute("SELECT * FROM result WHERE rollno=?", (self.var_rollno.get(),))
                row = cur.fetchone()
                if row:
                    messagebox.showerror("Error", "This roll number already exists", parent=self.root)
                else:
                    cur.execute("INSERT INTO result VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)", (
                        self.var_course.get(), self.var_name.get(), self.var_rollno.get(),
                        self.var_subject1.get(), self.var_subject2.get(), self.var_subject3.get(),
                        self.var_subject4.get(), self.var_subject5.get(), self.var_subject6.get(),
                        self.var_obtained.get(), self.var_total.get()
                    ))
                    con.commit()
                    messagebox.showinfo("Success", "Data saved successfully", parent=self.root)
                    self.fetch_data() # Refresh the table display
        except Exception as ex:
            messagebox.showerror("Error", f"Error due to {str(ex)}", parent=self.root)
        finally:
            con.close()

    def fetch_data(self):
        """
        Retrieves all student result records from the database
        and populates the Treeview table.
        """
        con = sqlite3.connect("data.db")
        cur = con.cursor()
        try:
            # Explicitly select all 11 columns to ensure the correct number of values are returned
            cur.execute("SELECT course, name, rollno, subject1, subject2, subject3, subject4, subject5, subject6, obtained_marks, total_marks FROM result")
            rows = cur.fetchall()
            self.result_table.delete(*self.result_table.get_children()) # Clear existing data in the table
            for row in rows:
                self.result_table.insert('', END, values=row) # Insert each row into the table
        except Exception as ex:
            messagebox.showerror("Error", f"Error due to {str(ex)}", parent=self.root)
        finally:
            con.close()

    def get_data(self, ev):
        """
        Populates the input fields with data from the selected row in the Treeview table.
        """
        selected = self.result_table.focus()
        data = self.result_table.item(selected)["values"]
        if data:
            # Ensure 11 values are always present for unpacking
            if len(data) == 11:
                self.var_course.set(data[0])
                self.var_name.set(data[1])
                self.var_rollno.set(data[2])
                self.var_subject1.set(data[3])
                self.var_subject2.set(data[4])
                self.var_subject3.set(data[5])
                self.var_subject4.set(data[6])
                self.var_subject5.set(data[7])
                self.var_subject6.set(data[8])
                self.var_obtained.set(data[9])
                self.var_total.set(data[10])
            else:
                messagebox.showwarning("Data Mismatch", "Selected row has an unexpected number of columns.", parent=self.root)


    def update(self):
        """
        Updates an existing student result record in the database
        based on the roll number.
        """
        con = sqlite3.connect("data.db")
        cur = con.cursor()
        try:
            cur.execute("UPDATE result SET course=?, name=?, subject1=?, subject2=?, subject3=?, subject4=?, subject5=?, subject6=?, obtained_marks=?, total_marks=? WHERE rollno=?", (
                self.var_course.get(), self.var_name.get(), self.var_subject1.get(), self.var_subject2.get(),
                self.var_subject3.get(), self.var_subject4.get(), self.var_subject5.get(), self.var_subject6.get(),
                self.var_obtained.get(), self.var_total.get(), self.var_rollno.get()
            ))
            con.commit()
            messagebox.showinfo("Success", "Data updated successfully", parent=self.root)
            self.fetch_data() # Refresh the table display
        except Exception as ex:
            messagebox.showerror("Error", f"Error due to {str(ex)}", parent=self.root)
        finally:
            con.close()

    def delete(self):
        """
        Deletes a student result record from the database based on the roll number.
        """
        con = sqlite3.connect("data.db")
        cur = con.cursor()
        try:
            cur.execute("DELETE FROM result WHERE rollno=?", (self.var_rollno.get(),))
            con.commit()
            messagebox.showinfo("Success", "Data deleted successfully", parent=self.root)
            self.fetch_data() # Refresh the table display
            self.clear() # Clear input fields after deletion
        except Exception as ex:
            messagebox.showerror("Error", f"Error due to {str(ex)}", parent=self.root)
        finally:
            con.close()

    def clear(self):
        """
        Clears all input fields in the form.
        """
        self.var_course.set("")
        self.var_name.set("")
        self.var_rollno.set("")
        self.var_subject1.set(0)
        self.var_subject2.set(0)
        self.var_subject3.set(0)
        self.var_subject4.set(0)
        self.var_subject5.set(0)
        self.var_subject6.set(0)
        self.var_obtained.set(0)
        self.var_total.set(0)

if __name__ == "__main__":
    create_db() # Ensure the database and table are created/recreated
    root = Tk()
    app = resultClass(root)
    root.mainloop()
