from db import connect_db
from datetime import datetime
from tabulate import tabulate
import sqlite3

def add_feedback(patient_id, comment, rating):
    try:
        conn = connect_db()
        cursor = conn.cursor()
        date = datetime.now().strftime("%Y-%m-%d")
        cursor.execute('''
            INSERT INTO FEEDBACK (patient_id, comment, rating, date)
            VALUES (?, ?, ?, ?)
        ''', (patient_id, comment, rating, date))
        conn.commit()
        print("...... Feedback submitted ........")
    except sqlite3.Error as e:
        print(f"Error submitting feedback: {e}")
    finally:
        if conn:
            conn.close()


def view_feedback():
    try:
        conn = connect_db()
        cursor = conn.cursor()
        cursor.execute('''
            SELECT f.feedback_id, p.name, f.comment, f.rating, f.date
            FROM FEEDBACK f
            JOIN PATIENT p ON f.patient_id = p.patient_id
            ORDER BY f.date DESC
        ''')
        rows = cursor.fetchall()

        if not rows:
            print("\n------ No feedback available---------\n")
            return

        headers = ["Feedback ID", "Patient Name", "Comment", "Rating", "Date"]
        print("\n----- Patient Feedback ---\n")
        print(tabulate(rows, headers=headers, tablefmt="fancy_grid"))

    except sqlite3.Error as e:
        print(f"Error retrieving feedback: {e}")
    finally:
        if conn:
            conn.close()