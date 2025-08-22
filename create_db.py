import sqlite3
import os
from tkinter import messagebox

def create_tables():
    """
    Creates the necessary SQLite database and tables (students, course).
    This version ensures a clean slate by dropping tables if they exist.
    """
    try:
        con = sqlite3.connect(database="data.db")
        cur = con.cursor()

        # --- IMPORTANT: Drop tables if they exist to ensure a fresh schema ---
        cur.execute("DROP TABLE IF EXISTS students")
        cur.execute("DROP TABLE IF EXISTS course")
        con.commit()
        print("Existing tables dropped (if any).")
        # -------------------------------------------------------------------

        # Create students table if it doesn't exist
        # Ensure 'rollno' is defined as PRIMARY KEY TEXT
        cur.execute("""
            CREATE TABLE IF NOT EXISTS students (
                rollno TEXT PRIMARY KEY,
                name TEXT,
                email TEXT,
                gender TEXT,
                dob TEXT,
                contact TEXT,
                admission_date TEXT,
                course TEXT,
                state TEXT,
                city TEXT,
                pincode TEXT,
                address TEXT
            )
        """)
        con.commit()
        print("Students table created or already exists.")

        # Create course table if it doesn't exist
        # Updated to match column names and primary key usage in CourseClass
        cur.execute("""
            CREATE TABLE IF NOT EXISTS course (
                course TEXT,         -- Corresponds to CourseClass.var_course (e.g., "BSC (CS)")
                name TEXT PRIMARY KEY, -- Corresponds to CourseClass.var_name (e.g., "BCA_001"), used as unique ID
                duration TEXT,
                charges TEXT,        -- Renamed from 'fees' to 'charges'
                description TEXT
                column TEXT
                roll no TEXT
                    
            )
        """)
        con.commit()
        print("Course table created or already exists.")

        # Optional: Insert some default courses if the table is empty
        # Check if the table is truly empty after potential recreation
        cur.execute("SELECT COUNT(*) FROM course")
        

    except sqlite3.Error as e:
        print(f"Database error: {e}")
        messagebox.showerror("Database Error", f"Failed to create database tables. Error: {e}")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")
        messagebox.showerror("Error", f"An unexpected error occurred during database creation: {e}")
    finally:
        if con:
            con.close()

if __name__ == "__main__":
    create_tables()
    print("Database setup complete.")
