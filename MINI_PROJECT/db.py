import sqlite3
def connect_db():
    conn = sqlite3.connect("Hospital.db")
    conn.execute("PRAGMA foreign_keys = ON")
    return conn
def create_tables():
    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS PATIENT (
            patient_id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            age INTEGER,
            gender TEXT,               
            nationality TEXT,
            address TEXT,     
            contact_no TEXT,       
            email TEXT UNIQUE,
            valid_document TEXT,
            document_no TEXT UNIQUE           
        )
    """)
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS DOCTOR (
            doctor_id INTEGER PRIMARY KEY AUTOINCREMENT,
            doctor_name TEXT NOT NULL,
            speciality TEXT,
            contact_no TEXT,
            email TEXT UNIQUE      
        )
    """)
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS APPOINTMENT (
            appointment_id INTEGER PRIMARY KEY AUTOINCREMENT,
            patient_id INTEGER NOT NULL,
            doctor_id INTEGER NOT NULL, 
            date TEXT NOT NULL,
            time TEXT NOT NULL,
            notes TEXT,
            FOREIGN KEY (patient_id) REFERENCES PATIENT(patient_id),
            FOREIGN KEY (doctor_id) REFERENCES DOCTOR(doctor_id)    
        )
    """)
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS BILLING (
            bill_id INTEGER PRIMARY KEY AUTOINCREMENT,
            patient_id INTEGER,
            bill_details TEXT NOT NULL,       
            amount REAL NOT NULL,
            status TEXT NOT NULL,
            payment_method TEXT,
            date TEXT NOT NULL,
            FOREIGN KEY (patient_id) REFERENCES PATIENT(patient_id)
        )
    """) 
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS MEDICAL_REPORTS (
            report_id INTEGER PRIMARY KEY AUTOINCREMENT,
            patient_id INTEGER,
            doctor_id INTEGER,
            diagnosis TEXT NOT NULL,
            treatment TEXT NOT NULL,             
            prescription TEXT NOT NULL,    
            date TEXT,
            FOREIGN KEY (patient_id) REFERENCES PATIENT(patient_id),
            FOREIGN KEY (doctor_id) REFERENCES DOCTOR(doctor_id)
        )
    """)
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS FEEDBACK (
            feedback_id INTEGER PRIMARY KEY AUTOINCREMENT,
            patient_id INTEGER,
            comment TEXT,
            rating INTEGER CHECK (rating >= 1 AND rating <= 5),
            date TEXT,
            FOREIGN KEY (patient_id) REFERENCES PATIENT(patient_id)
        )
    """)
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS USERS (
            user_id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL,
            role TEXT NOT NULL CHECK(role IN ('admin', 'receptionist', 'patient', 'doctor')),
            linked_patient_id INTEGER,
            FOREIGN KEY (linked_patient_id) REFERENCES PATIENT(patient_id)
        )
    """)
    conn.commit()
    conn.close()

    