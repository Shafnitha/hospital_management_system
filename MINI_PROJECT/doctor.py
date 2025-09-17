import sqlite3
from db import connect_db
from tabulate import tabulate
def add_doctor(doctor_name, speciality, contact_no, email):
    try:
        conn = connect_db()
        cursor = conn.cursor()
        cursor.execute("""
            INSERT INTO DOCTOR (doctor_name, speciality, contact_no, email)
            VALUES (?, ?, ?, ?)
        """, (doctor_name, speciality, contact_no, email))
        conn.commit()
        print("------- Doctor added successfully --------")
    except sqlite3.Error as e:
        print(f"Error adding doctor: {e}")
    finally:
        if conn:
            conn.close()
def view_doctors():
    try:
        conn = connect_db()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM DOCTOR")
        rows = cursor.fetchall()
        headers = ("Doctor ID", "Name", "Speciality", "Contact No", "Email")
        if rows:
            print(tabulate(rows, headers, tablefmt="double_grid"))
        else:
            print("-------- No doctors found in the system -----------")
    except sqlite3.Error as e:
        print(f"Error viewing doctors: {e}")
    finally:
        if conn:
            conn.close()
def delete_doctor(doctor_id):
    try:
        conn = connect_db()
        cursor = conn.cursor()
        cursor.execute("DELETE FROM DOCTOR WHERE doctor_id = ?", (doctor_id,))
        conn.commit()
        if cursor.rowcount == 0:
            print("--------- No doctor found with that ID -----------")
        else:
            print("------------ Doctor deleted successfully -----------")
    except sqlite3.Error as e:
        print(f"Error deleting doctor: {e}")
    finally:
        if conn:
            conn.close()
def update_doctor_details(doctor_id):
    try:
        conn = connect_db()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM DOCTOR WHERE doctor_id = ?", (doctor_id,))
        doctor = cursor.fetchone()
        if not doctor:
            print("------------ No doctor found with that ID -------------")
            return False
        _, name, speciality, contact, email = doctor
        new_name = input(f"Edit Name [{name}]: ") or name
        new_speciality = input(f"Edit Speciality [{speciality}]: ") or speciality
        new_contact = input(f"Edit Contact No [{contact}]: ") or contact
        new_email = input(f"Edit Email [{email}]: ") or email
        cursor.execute("""
            UPDATE DOCTOR
            SET doctor_name = ?, speciality = ?, contact_no = ?, email = ?
            WHERE doctor_id = ?
        """, (new_name, new_speciality, new_contact, new_email, doctor_id))
        conn.commit()
        print("---------- Doctor details updated successfully ------------")
        return True
    except sqlite3.Error as e:
        print(f"Error updating doctor details: {e}")
        return False
    finally:
        if conn:
            conn.close()