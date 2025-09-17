import sqlite3
from db import connect_db

ROLES = ('admin', 'receptionist', 'patient', 'doctor')

def create_user(username, password, role, linked_patient_id=None):
    if role not in ROLES:
        print("-----Invalid role--------")
        return False
    try:
        with connect_db() as conn:
            conn.execute("""
                INSERT INTO USERS (username, password, role, linked_patient_id)
                VALUES (?, ?, ?, ?)
            """, (username, password, role, linked_patient_id))
            print(f"---User '{username}' created---- Role :{role}")
            return True
    except sqlite3.IntegrityError:
        print("-----Username already exists-------")
    except Exception as e:
        print(f"-------- Error: {e}------")
    return False

def login(username, password):
    try:
        with connect_db() as conn:
            user = conn.execute("""
                SELECT user_id, role, linked_patient_id
                FROM USERS WHERE username = ? AND password = ?
            """, (username, password)).fetchone()
            if not user:
                print("---- Invalid username or password------")
                return None
            uid, role, pid = user
            if role == 'patient':
                entered = input("Enter Patient ID: ").strip()
                if not entered.isdigit() or int(entered) != pid:
                    print("------ Patient ID mismatch----")
                    return None
            print(f"✅ Logged in as {username} ({role})")
            return {"user_id": uid, "role": role, "linked_patient_id": pid}
    except Exception as e:
        print(f"-----Login error: {e}-----")
        return None

def register():
    print("=== Register ===")
    username = input("Username: ").strip()
    password = input("Password: ").strip()
    role = input("Role (admin/receptionist/patient/doctor): ").strip().lower()
    if not username or not password or role not in ROLES:
        print("------- Invalid input-------")
        return
    pid = None
    if role == 'patient':
        entered = input("Patient ID: ").strip()
        if not entered.isdigit():
            print("-------Invalid Patient ID-------")
            return
        pid = int(entered)
    if create_user(username, password, role, pid):
        print("--------Registration successful-------")
    else:
        print("------ Registration failed-------")