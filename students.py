import streamlit as st
import sqlite3
import pandas as pd

# Database connection
conn = sqlite3.connect("students.db", check_same_thread=False)
cursor = conn.cursor()

# Create table
cursor.execute("""
CREATE TABLE IF NOT EXISTS students(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    email TEXT,
    phone TEXT,
    department TEXT,
    year INTEGER
)
""")
conn.commit()

# Page title
st.title("Student Management System")

menu = ("Add Student", "View Students", "Update Students", "Delete Students")
choice = st.sidebar.selectbox("Menu", menu)

# Add Student
if choice == "Add Student":
    st.subheader("Add New Student")

    name = st.text_input("Name")
    email = st.text_input("Email")
    phone = st.text_input("Phone")
    department = st.selectbox("Department", ("CSE", "AIML", "DS"))
    year = st.selectbox("Year", [1, 2, 3, 4])

    if st.button("SAVE"):
        cursor.execute(
            "INSERT INTO students(name,email,phone,department,year) VALUES (?,?,?,?,?)",
            (name, email, phone, department, year)
        )
        conn.commit()
        st.success("Student added successfully!")
