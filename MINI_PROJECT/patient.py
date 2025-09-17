from db import connect_db
from tabulate import tabulate
def add_patient(name, age, gender, nationality, address, contact_no, email, doc, doc_no):
    conn = connect_db()
    cursor = conn.cursor()
    try:
        cursor.execute("""
            INSERT INTO PATIENT 
            (name, age, gender, nationality, address, contact_no, email, valid_document, document_no)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (name, age, gender, nationality, address, contact_no, email, doc, doc_no))
        conn.commit()
        print("---------Patient added successfully----------")
    except Exception as e:
        print(f"Error adding patient: {e}")
    finally:
        conn.close()
def view_patients():
    conn = connect_db()
    cursor = conn.cursor()
    try:
        cursor.execute("SELECT * FROM PATIENT")
        rows = cursor.fetchall()
        headers = (
            "Patient ID", "Name", "Age", "Gender", "Nationality", 
            "Address", "Contact No", "Email", "Document", "Document No"
        )
        if rows:
            print(tabulate(rows, headers, tablefmt="double_grid"))
        else:
            print("----------No patients found---------")
    except Exception as e:
        print(f"Error fetching patients: {e}")
    finally:
        conn.close()
def delete_patient(patient_id):
    conn = connect_db()
    cursor = conn.cursor()
    try:
        cursor.execute("DELETE FROM PATIENT WHERE patient_id = ?", (patient_id,))
        conn.commit()
        if cursor.rowcount == 0:
            print("--------- No patient found with that ID----------")
        else:
            print("-------- Patient deleted successfully----------")
    except Exception as e:
        print(f"Error deleting patient: {e}")
    finally:
        conn.close()
def update_patient_details(patient_id):
    conn = connect_db()
    cursor = conn.cursor()
    try:
        cursor.execute("SELECT * FROM PATIENT WHERE patient_id = ?", (patient_id,))
        patient = cursor.fetchone()
        if not patient:
            print("--------No patient found with that ID---------")
            return False
        _, name, age, gender, nationality, address, contact_no, email, doc, doc_no = patient
        new_name = input(f"Edit Name [{name}]: ") or name
        new_age_input = input(f"Edit Age [{age}]: ") or str(age)
        new_gender = input(f"Edit Gender [{gender}]: ") or gender
        new_nationality = input(f"Edit Nationality [{nationality}]: ") or nationality
        new_address = input(f"Edit Address [{address}]: ") or address
        new_contact_no = input(f"Edit Contact No [{contact_no}]: ") or contact_no
        new_email = input(f"Edit Email [{email}]: ") or email
        new_doc = input(f"Edit Document Type [{doc}]: ") or doc
        new_doc_no = input(f"Edit Document No [{doc_no}]: ") or doc_no
        try:
            new_age = int(new_age_input)
        except ValueError:
            print("-------- Invalid age. Must be a number---------")
            return False
        cursor.execute("""
            UPDATE PATIENT
            SET name = ?, age = ?, gender = ?, nationality = ?, address = ?, 
                contact_no = ?, email = ?, valid_document = ?, document_no = ?
            WHERE patient_id = ?
        """, (
            new_name, new_age, new_gender, new_nationality, new_address,
            new_contact_no, new_email, new_doc, new_doc_no, patient_id
        ))
        conn.commit()
        print("---------- Patient details updated successfully---------")
        return True
    except Exception as e:
        print(f"Error updating patient: {e}")
        return False
    finally:
        conn.close()