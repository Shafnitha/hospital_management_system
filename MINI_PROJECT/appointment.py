from db import connect_db
from tabulate import tabulate
import sqlite3
def schedule_appointment(patient_id, doctor_id, date, time, notes):
    try:
        conn = connect_db()
        cursor = conn.cursor()
        cursor.execute("SELECT 1 FROM PATIENT WHERE patient_id = ?", (patient_id,))
        if cursor.fetchone() is None:
            print(f"Patient ID {patient_id} does not exist.")
            return False
        cursor.execute("SELECT 1 FROM DOCTOR WHERE doctor_id = ?", (doctor_id,))
        if cursor.fetchone() is None:
            print(f"Doctor ID {doctor_id} does not exist.")
            return False
        cursor.execute('''
            INSERT INTO APPOINTMENT (patient_id, doctor_id, date, time, notes)
            VALUES (?, ?, ?, ?, ?)
        ''', (patient_id, doctor_id, date, time, notes))
        conn.commit()
        print("--------- Appointment scheduled successfully ---------")
        return True
    except sqlite3.Error as e:
        print(f"Error scheduling appointment: {e}")
        return False
    finally:
        if conn:
            conn.close()
def view_appointments(role, user_id=None):
    try:
        conn = connect_db()
        cursor = conn.cursor()
        if role in ['admin', 'receptionist']:
            cursor.execute('''
                SELECT 
                    a.appointment_id,
                    p.name AS patient_name,
                    d.doctor_name AS doctor_name,
                    a.date,
                    a.time,
                    a.notes
                FROM appointment a
                JOIN patient p ON a.patient_id = p.patient_id
                JOIN doctor d ON a.doctor_id = d.doctor_id
                ORDER BY a.date, a.time
            ''')
        elif role == 'doctor' and user_id:
            cursor.execute('''
                SELECT 
                    a.appointment_id,
                    p.name AS patient_name,
                    d.doctor_name AS doctor_name,
                    a.date,
                    a.time,
                    a.notes
                FROM appointment a
                JOIN patient p ON a.patient_id = p.patient_id
                JOIN doctor d ON a.doctor_id = d.doctor_id
                WHERE a.doctor_id = ?
                ORDER BY a.date, a.time
            ''', (user_id,))
        elif role == 'patient' and user_id:
            cursor.execute('''
                SELECT 
                    a.appointment_id,
                    p.name AS patient_name,
                    d.doctor_name AS doctor_name,
                    a.date,
                    a.time,
                    a.notes
                FROM appointment a
                JOIN patient p ON a.patient_id = p.patient_id
                JOIN doctor d ON a.doctor_id = d.doctor_id
                WHERE a.patient_id = ?
                ORDER BY a.date, a.time
            ''', (user_id,))
        else:
            print("------- Invalid role or missing user ID ----------")
            return
        rows = cursor.fetchall()
        if rows:
            headers = ("Appointment No", "Patient Name", "Doctor Name", "Date", "Time", "Notes")
            print(tabulate(rows, headers, tablefmt="double_grid"))
        else:
            print("-------- No appointments found ----------")
    except sqlite3.Error as e:
        print(f"Error viewing appointments: {e}")
    finally:
        if conn:
            conn.close()
def reschedule_appointment(appointment_id, new_date, new_time, new_notes):
    try:
        conn = connect_db()
        cursor = conn.cursor()
        cursor.execute('''
                       
            UPDATE APPOINTMENT
            SET date = ?, time = ?, notes = ?
            WHERE appointment_id = ?
        ''', (new_date, new_time, new_notes, appointment_id))
        if cursor.rowcount == 0:
            print("------- Appointment not found -------")
        else:
            print("--------- Appointment rescheduled successfully --------")
        conn.commit()
    except sqlite3.Error as e:
        print(f"Error rescheduling appointment: {e}")
    finally:
        if conn:
            conn.close()
def delete_appointment(appointment_id):
    try:
        conn = connect_db()
        cursor = conn.cursor()
        cursor.execute('DELETE FROM APPOINTMENT WHERE appointment_id = ?', (appointment_id,))
        if cursor.rowcount == 0:
            print("--------- Appointment not found ----------")
        else:
            print("---------- Appointment cancelled successfully ---------")
        conn.commit()
    except sqlite3.Error as e:
        print(f"Error deleting appointment: {e}")
    finally:
        if conn:
            conn.close()
