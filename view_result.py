from tkinter import *
from tkinter import ttk, messagebox
import sqlite3

# Database setup for results
def create_db():
    """
    Creates or connects to the SQLite database 'data.db' and ensures
    the 'result' table exists with the necessary columns.
    """
    con = sqlite3.connect("data.db")
    cur = con.cursor()
    # This ensures that the 'result' table exists without dropping it every time.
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

class viewresult:
    """
    A Tkinter application to view student results from an SQLite database.
    Users can search for results by roll number and see detailed marks,
    percentage, and pass/fail status.
    """
    def __init__(self, root):
        """
        Initializes the Tkinter window and sets up the UI elements.
        """
        self.root = root
        self.root.title("Student Result Viewer")
        self.root.geometry("800x600") # Adjusted size for a simpler view
        self.root.config(bg="white")

        # Title label for the application
        title = Label(self.root, text="Student Result View", font=("goudy old style", 30, "bold"), bg="#033054", fg="white")
        title.pack(pady=20, fill=X)

        # Search Frame: Contains input for roll number and search/clear buttons
        search_frame = Frame(self.root, bg="white", bd=2, relief=GROOVE)
        search_frame.pack(pady=10)

        lbl_rollno = Label(search_frame, text="Enter Roll No:", font=("times new roman", 18), bg="white")
        lbl_rollno.grid(row=0, column=0, padx=10, pady=10)

        self.var_search_rollno = StringVar()
        txt_rollno = Entry(search_frame, textvariable=self.var_search_rollno, font=("times new roman", 15), bg="lightyellow", width=20)
        txt_rollno.grid(row=0, column=1, padx=10, pady=10)

        btn_search = Button(search_frame, text="View Result", font=("times new roman", 15), bg="#2196f3", fg="white", cursor="hand2", command=self.view_result)
        btn_search.grid(row=0, column=2, padx=10, pady=10)

        btn_clear_search = Button(search_frame, text="Clear", font=("times new roman", 15), bg="gray", fg="white", cursor="hand2", command=self.clear_search)
        btn_clear_search.grid(row=0, column=3, padx=10, pady=10)

        # Result Display Frame: Where student information and marks will be shown
        self.result_display_frame = Frame(self.root, bg="white", bd=2, relief=GROOVE)
        self.result_display_frame.pack(pady=20, padx=20, fill=BOTH, expand=True)

        self.lbl_student_info = Label(self.result_display_frame, text="", font=("times new roman", 16, "bold"), bg="white", justify=LEFT)
        self.lbl_student_info.pack(anchor=W, pady=5)

        # Subject marks display labels, stored in a dictionary for easy access
        self.subject_labels = {}
        for i in range(1, 7):
            self.subject_labels[f"subject{i}"] = Label(self.result_display_frame, text=f"Subject {i}: ", font=("times new roman", 14), bg="white", justify=LEFT)
            self.subject_labels[f"subject{i}"].pack(anchor=W, pady=2, padx=10)

        self.lbl_obtained_marks = Label(self.result_display_frame, text="", font=("times new roman", 16, "bold"), bg="white", justify=LEFT)
        self.lbl_obtained_marks.pack(anchor=W, pady=5)

        self.lbl_total_marks = Label(self.result_display_frame, text="", font=("times new roman", 16, "bold"), bg="white", justify=LEFT)
        self.lbl_total_marks.pack(anchor=W, pady=5)

        # Percentage label
        self.lbl_percentage = Label(self.result_display_frame, text="", font=("times new roman", 16, "bold"), bg="white", justify=LEFT)
        self.lbl_percentage.pack(anchor=W, pady=5)

        self.lbl_status = Label(self.result_display_frame, text="", font=("times new roman", 20, "bold"), bg="white")
        self.lbl_status.pack(pady=15)

        # Initial message to guide the user
        self.initial_message_label = Label(self.result_display_frame, text="Enter Roll No. to view result.", font=("times new roman", 14, "italic"), fg="gray", bg="white")
        self.initial_message_label.place(relx=0.5, rely=0.5, anchor=CENTER) # Center the message
        
        # Initially hide the result display and show the initial message
        self.hide_result_display()

    def hide_result_display(self):
        """
        Hides all widgets related to displaying the result and shows the
        initial "Enter Roll No. to view result." message.
        """
        self.lbl_student_info.pack_forget()
        for label in self.subject_labels.values():
            label.pack_forget()
        self.lbl_obtained_marks.pack_forget()
        self.lbl_total_marks.pack_forget()
        self.lbl_percentage.pack_forget() # Hide percentage label
        self.lbl_status.pack_forget()
        # Show the initial message
        self.initial_message_label.place(relx=0.5, rely=0.5, anchor=CENTER)

    def show_result_display(self):
        """
        Hides the initial message and shows all widgets related to
        displaying the result.
        """
        # Hide the initial message
        self.initial_message_label.place_forget()
        # Show all result specific widgets
        self.lbl_student_info.pack(anchor=W, pady=5)
        for label in self.subject_labels.values():
            label.pack(anchor=W, pady=2, padx=10)
        self.lbl_obtained_marks.pack(anchor=W, pady=5)
        self.lbl_total_marks.pack(anchor=W, pady=5)
        self.lbl_percentage.pack(anchor=W, pady=5) # Show percentage label
        self.lbl_status.pack(pady=15)

    def view_result(self):
        """
        Fetches and displays the student's result based on the entered roll number.
        Handles cases where the roll number is empty or not found.
        """
        roll_no = self.var_search_rollno.get().strip() # remove leading/trailing whitespace
        if not roll_no:
            messagebox.showerror("Error", "Please enter a Roll Number to view the result.", parent=self.root)
            self.hide_result_display()
            return

        con = sqlite3.connect("data.db")
        cur = con.cursor()
        try:
            # Explicitly select all 11 columns to ensure the correct number of values are returned
            cur.execute("SELECT course, name, rollno, subject1, subject2, subject3, subject4, subject5, subject6, obtained_marks, total_marks FROM result WHERE rollno=?", (roll_no,))
            row = cur.fetchone()

            if row:
                self.show_result_display()
                # Unpack results from the fetched row (now guaranteed to be 11 values)
                course, name, rollno, sub1, sub2, sub3, sub4, sub5, sub6, obtained_marks, total_marks = row

                # Display Student Info
                self.lbl_student_info.config(text=f"Roll No: {rollno}\nName: {name}\nCourse: {course}")

                # Display Subject Marks
                self.subject_labels["subject1"].config(text=f"Subject 1: {sub1}")
                self.subject_labels["subject2"].config(text=f"Subject 2: {sub2}")
                self.subject_labels["subject3"].config(text=f"Subject 3: {sub3}")
                self.subject_labels["subject4"].config(text=f"Subject 4: {sub4}")
                self.subject_labels["subject5"].config(text=f"Subject 5: {sub5}")
                self.subject_labels["subject6"].config(text=f"Subject 6: {sub6}")

                # Display Total Marks
                self.lbl_obtained_marks.config(text=f"Total Obtained Marks: {obtained_marks}")
                self.lbl_total_marks.config(text=f"Total Possible Marks: {total_marks}")

                # Calculate and Display Percentage
                percentage = 0.0
                if total_marks > 0:
                    percentage = (obtained_marks / total_marks) * 100
                self.lbl_percentage.config(text=f"Percentage: {percentage:.2f}%") # Display with 2 decimal places

                # Calculate Pass/Fail Status (Example: 33% passing marks)
                if percentage >= 33: # Use calculated percentage for status
                    self.lbl_status.config(text="Status: PASS", fg="green")
                else:
                    self.lbl_status.config(text="Status: FAIL", fg="red")

            else:
                messagebox.showinfo("Not Found", f"No result found for Roll No: {roll_no}", parent=self.root)
                self.clear_search() # Clear search bar and reset display
        except Exception as ex:
            messagebox.showerror("Error", f"Error due to: {str(ex)}", parent=self.root)
            self.hide_result_display()
        finally:
            con.close()

    def clear_search(self):
        """
        Clears the search input field and resets the result display to its
        initial state (showing the "Enter Roll No. to view result." message).
        """
        self.var_search_rollno.set("")
        self.hide_result_display()
        # Clear content of labels as well when hiding
        self.lbl_student_info.config(text="")
        for label in self.subject_labels.values():
            label.config(text="")
        self.lbl_obtained_marks.config(text="")
        self.lbl_total_marks.config(text="")
        self.lbl_percentage.config(text="") # Clear percentage label
        self.lbl_status.config(text="")


if __name__ == "__main__":
    create_db() # Ensure the database and table are created
    root = Tk()
    obj = viewresult(root)
    root.mainloop()
