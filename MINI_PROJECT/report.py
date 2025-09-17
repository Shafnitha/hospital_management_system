from db import connect_db
from datetime import datetime
import sqlite3


def add_report(patient_id, doctor_id, diagnosis, treatment, prescription):
    try:
        conn = connect_db()
        cursor = conn.cursor()
        date = datetime.now().strftime("%Y-%m-%d")

        cursor.execute('''
            INSERT INTO MEDICAL_REPORTS (patient_id, doctor_id, diagnosis, treatment, prescription, date)
            VALUES (?, ?, ?, ?, ?, ?)
        ''', (patient_id, doctor_id, diagnosis, treatment, prescription, date))

        conn.commit()
        print("---------- Medical report saved ---------")
    except sqlite3.Error as e:
        print(f"Error saving medical report: {e}")
    finally:
        if conn:
            conn.close()


def view_reports(patient_id):

    try:
        conn = connect_db()
        cursor = conn.cursor()

        query = '''
            SELECT
                r.report_id,
                p.name AS patient_name,
                p.age,
                p.gender,
                p.contact_no,
                d.doctor_name,
                d.speciality,
                r.diagnosis,
                r.treatment,
                r.prescription,
                r.date
            FROM MEDICAL_REPORTS r
            JOIN PATIENT p ON r.patient_id = p.patient_id
            JOIN DOCTOR d ON r.doctor_id = d.doctor_id
            WHERE r.patient_id = ?
            ORDER BY r.date DESC
        '''
        cursor.execute(query, (patient_id,))
        rows = cursor.fetchall()

        if not rows:
            print(f"No medical reports found for Patient ID: {patient_id}")
            return

        for row in rows:
            (report_id, patient_name, age, gender, contact_no,
             doctor_name, speciality, diagnosis, treatment, prescription, report_date) = row

            print("\n================= MEDICAL REPORT ==========================\n")
            print(f"Report ID: {report_id}")
            print(f"Date: {report_date}")
            print(f"Patient Name: {patient_name}")
            print(f"Age: {age}  Sex: {gender}  Contact: {contact_no}")
            print(f"Doctor: Dr. {doctor_name} , {speciality}")
            print("\nDiagnosis:")
            print(f"- {diagnosis}")
            print("\nTreatment Plan:")
            print(f"- {treatment}")
            print("\nPrescription:")
            print(f"- {prescription}")
            print("==============================================================")

        return rows

    except sqlite3.Error as e:
        print(f"Error retrieving reports: {e}")
    finally:
        if conn:
            conn.close()


def update_report(report_id, new_diagnosis, new_treatment, new_prescription):
    try:
        conn = connect_db()
        cursor = conn.cursor()

        cursor.execute('''
            UPDATE MEDICAL_REPORTS
            SET diagnosis = ?, treatment = ?, prescription = ?, date = ?
            WHERE report_id = ?
        ''', (new_diagnosis, new_treatment, new_prescription, datetime.now().strftime("%Y-%m-%d"), report_id))

        if cursor.rowcount == 0:
            print("------- Report not found or nothing to update -----")
        else:
            print("-------- Medical report updated successfully ---------")

        conn.commit()
    except sqlite3.Error as e:
        print(f"Error updating medical report: {e}")
    finally:
        if conn:
            conn.close()
