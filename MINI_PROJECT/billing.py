from db import connect_db
from datetime import datetime
from tabulate import tabulate
import sqlite3

def add_bill(patient_id, bill_details, amount, status, payment_method):
    try:
        conn = connect_db()
        cursor = conn.cursor()
        date = datetime.now().strftime("%Y-%m-%d")
        
        cursor.execute("SELECT 1 FROM PATIENT WHERE patient_id = ?", (patient_id,))
        if cursor.fetchone() is None:
            print(f"Patient ID {patient_id} does not exist.")
            return False

        cursor.execute('''
            INSERT INTO BILLING (patient_id, bill_details, amount, status, payment_method, date)
            VALUES (?, ?, ?, ?, ?, ?)
        ''', (patient_id, bill_details, amount, status, payment_method, date))

        conn.commit()
        print("....... Bill added successfully ........")
        return True

    except sqlite3.Error as e:
        print(f"Error adding bill: {e}")
        return False

    finally:
        if conn:
            conn.close()


def view_bills(role, user_id=None):
    try:
        conn = connect_db()
        cursor = conn.cursor()

        if role in ['admin', 'receptionist']:
            cursor.execute('''
                SELECT 
                    b.bill_id,
                    p.name AS patient_name,
                    b.bill_details,       
                    b.amount,
                    b.status,
                    b.payment_method,
                    b.date
                FROM billing b
                JOIN patient p ON b.patient_id = p.patient_id
                ORDER BY b.date DESC
            ''')
        elif role == 'patient' and user_id:
            cursor.execute('''
                SELECT 
                    b.bill_id,     
                    p.name AS patient_name,
                    b.bill_details,       
                    b.amount,
                    b.status,
                    b.payment_method,
                    b.date
                FROM billing b
                JOIN patient p ON b.patient_id = p.patient_id
                WHERE b.patient_id = ?
                ORDER BY b.date DESC
            ''', (user_id,))
        else:
            print("-------- Invalid role or missing user ID ------------")
            return

        rows = cursor.fetchall()

        if rows:
            headers = ("Bill No", "Patient Name", "Bill Details", "Amount (AED)", "Status", "Payment Method", "Date")
            print(tabulate(rows, headers=headers, tablefmt="fancy_grid"))
        else:
            print("........ No billing records found ........")

    except sqlite3.Error as e:
        print(f"Error viewing bills: {e}")

    finally:
        if conn:
            conn.close()


def delete_bill(bill_id):
    try:
        conn = connect_db()
        cursor = conn.cursor()

        cursor.execute("SELECT * FROM BILLING WHERE bill_id = ?", (bill_id,))
        bill = cursor.fetchone()

        if bill is None:
            print(f"---------- No bill found with ID {bill_id} ----------")
        else:
            cursor.execute("DELETE FROM BILLING WHERE bill_id = ?", (bill_id,))
            conn.commit()
            print("--------- Bill deleted successfully ---------")

    except sqlite3.Error as e:
        print(f"Error deleting bill: {e}")

    finally:
        if conn:
            conn.close()