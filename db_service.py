import sqlite3
import os
from datetime import datetime

DB_NAME = "booking.db"

def init_db():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    
    # Create Services table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS Services (
            service_id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            price REAL NOT NULL,
            duration_minutes INTEGER NOT NULL,
            category TEXT NOT NULL
        )
    """)
    
    # Create Appointments table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS Appointments (
            appointment_id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_name TEXT NOT NULL,
            email TEXT NOT NULL,
            phone TEXT NOT NULL,
            service TEXT NOT NULL,
            date TEXT NOT NULL,
            time TEXT NOT NULL,
            status TEXT NOT NULL
        )
    """)
    
    # Seed Services if empty
    cursor.execute("SELECT COUNT(*) FROM Services")
    if cursor.fetchone()[0] == 0:
        services = [
            ("Haircut", 30.0, 45, "Hair"),
            ("Beard Trim", 15.0, 20, "Hair"),
            ("Massage", 80.0, 60, "Spa"),
            ("Facial", 60.0, 45, "Spa"),
            ("Manicure", 25.0, 30, "Nails")
        ]
        cursor.executemany("INSERT INTO Services (name, price, duration_minutes, category) VALUES (?, ?, ?, ?)", services)
        
    conn.commit()
    conn.close()

def get_services():
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM Services")
    rows = cursor.fetchall()
    conn.close()
    return [dict(row) for row in rows]

def get_appointments_for_date(date: str):
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM Appointments WHERE date = ?", (date,))
    rows = cursor.fetchall()
    conn.close()
    return [dict(row) for row in rows]

def book_appointment(user_name: str, email: str, phone: str, service: str, date: str, time: str) -> bool:
    try:
        conn = sqlite3.connect(DB_NAME)
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO Appointments (user_name, email, phone, service, date, time, status) VALUES (?, ?, ?, ?, ?, ?, ?)",
            (user_name, email, phone, service, date, time, "CONFIRMED")
        )
        conn.commit()
        conn.close()
        return True
    except Exception as e:
        print(f"Error booking appointment: {e}")
        return False

# Initialize the database when this script is imported
init_db()
