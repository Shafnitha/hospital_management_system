from db import create_tables
from tabulate import tabulate
import patient, doctor, appointment, billing, report, feedback, users
# -------------------- Menus --------------------

def print_header(title):
    print("\n" + "=" * 50)
    print(f"🩺 {title.center(40)} 🩺")
    print("=" * 50)

# -------------------- Patient Menu --------------------
def patient_menu():
    while True:
        print_header("Patient Menu")
        items = [
            ["1", " Add Patient"],
            ["2", " View Patients"],
            ["3", " Update Patient"],
            ["4", " Delete Patient"],
            ["0", " Back"]
        ]
        print(tabulate(items, headers=["Option", "Action"], tablefmt="fancy_grid"))
        option = input("Enter option: ")
        try:
            if option == '1':
                name = input("Name: ")
                age = int(input("Age: "))
                gender = input("Gender (Male/Female/Others): ")
                nationality = input("Nationality: ")
                address = input("Address: ")
                contact_no = input("Contact No: ")
                email = input("Email ID: ")
                doc = input("Document Type (ID card/Passport/Visa/Birth Certificate/Driving License/Others) : ")
                doc_no = input(f"{doc} No: ")
                try:
                    patient.add_patient(name, age, gender, nationality, address, contact_no, email, doc, doc_no)
                except Exception as e:
                    print(f"❌ Failed to add patient: {e}")
            elif option == '2':
                try:
                    patient.view_patients()
                except Exception as e:
                    print(f"❌ Could not retrieve patients: {e}")
            elif option == '3':
                pid = int(input("Enter Patient ID to update: "))
                try:
                    patient.update_patient_details(pid)
                except Exception as e:
                    print(f"❌ Failed to update patient: {e}")
            elif option == '4':
                pid = int(input("Enter Patient ID to delete: "))
                try:
                    patient.delete_patient(pid)
                except Exception as e:
                    print(f"❌ Failed to delete patient: {e}")
            elif option == '0':
                break
            else:
                print("⚠️ Invalid option. Try again.")
        except ValueError:
            print("⚠️ Invalid input type. Please enter the correct data format.")

# -------------------- Doctor Menu --------------------
def doctor_menu():
    while True:
        print_header("Doctor Menu")
        items = [
            ["1", " Add Doctor"],
            ["2", " View Doctors"],
            ["3", " Update Doctor"],
            ["4", " Delete Doctor"],
            ["0", " Back"]
        ]
        print(tabulate(items, headers=["Option", "Action"], tablefmt="fancy_grid"))
        option = input("Enter choice: ")

        try:
            if option == '1':
                name = input("Doctor Name: ")
                speciality = input("Speciality: ")
                contact = input("Contact No: ")
                email = input("Email: ")
                try:
                    doctor.add_doctor(name, speciality, contact, email)
                except Exception as e:
                    print(f"❌ Failed to add doctor: {e}")
            elif option == '2':
                try:
                    doctor.view_doctors()
                except Exception as e:
                    print(f"❌ Could not retrieve doctors: {e}")
            elif option == '3':
                did = int(input("Doctor ID to update: "))
                try:
                    doctor.update_doctor_details(did)
                except Exception as e:
                    print(f"❌ Failed to update doctor: {e}")
            elif option == '4':
                did = int(input("Doctor ID to delete: "))
                try:
                    doctor.delete_doctor(did)
                except Exception as e:
                    print(f"❌ Failed to delete doctor: {e}")
            elif option == '0':
                break
            else:
                print("⚠️ Invalid option. Try again.")
        except ValueError:
            print("⚠️ Invalid input type. Please enter the correct data format.")

# -------------------- Appointment Menu --------------------
def appointment_menu():
    while True:
        print_header("Appointment Menu")
        items = [
            ["1", " Schedule Appointment"],
            ["2", " View Appointments"],
            ["3", " Reschedule Appointment"],
            ["4", " Cancel Appointment"],
            ["0", " Back"]
        ]
        print(tabulate(items, headers=["Option", "Action"], tablefmt="fancy_grid"))
        option = input("Enter option: ")

        try:
            if option == '1':
                pid = int(input("Patient ID: "))
                did = int(input("Doctor ID: "))
                date = input("Date (DD-MM-YYYY): ")
                time = input("Time (HH:MM): ")
                notes = input("Notes(Optional): ")
                try:
                    appointment.schedule_appointment(pid, did, date, time, notes)
                except Exception as e:
                    print(f"❌ Failed to schedule appointment: {e}")
            elif option == '2':
                try:
                    # Original code had: role='admin'or 'receptionist' which always evaluates to 'admin'.
                    # Probably want to allow both roles - let's assume 'admin' for now
                    appointment.view_appointments(role='admin')
                except Exception as e:
                    print(f"❌ Could not retrieve appointments: {e}")
            elif option == '3':
                aid = int(input("Appointment No to Reschedule: "))
                date = input("New Date: ")
                time = input("New Time: ")
                notes = input("Updated Notes: ")
                try:
                    appointment.reschedule_appointment(aid, date, time, notes)
                except Exception as e:
                    print(f"❌ Failed to reschedule appointment: {e}")
            elif option == '4':
                aid = int(input("Appointment No to Cancel: "))
                try:
                    appointment.delete_appointment(aid)
                except Exception as e:
                    print(f"❌ Failed to cancel appointment: {e}")
            elif option == '0':
                break
            else:
                print("⚠️ Invalid option.")
        except ValueError:
            print("⚠️ Invalid input type. Please enter the correct data format.")

# -------------------- Billing Menu --------------------
def billing_menu():
    while True:
        print_header("Billing Menu")
        items = [
            ["1", " Add Bill"],
            ["2", " View Bills"],
            ["3", " Delete Bill"],
            ["0", " Back"]
        ]
        print(tabulate(items, headers=["Option", "Action"], tablefmt="fancy_grid"))
        option = input("Enter option: ")
        try:
            if option == '1':
                pid = int(input("Patient ID: "))
                details = input("Billing Details: ")
                amount = float(input("Amount (AED): "))
                status = input("Status (Paid/Pending): ")
                payment_method = input("Payment Method (Cash/Card/Transfer): ")
                try:
                    billing.add_bill(pid, details, amount, status, payment_method)
                except Exception as e:
                    print(f"❌ Failed to add bill: {e}")
            elif option == '2':
                try:
                    billing.view_bills(role='admin')
                except Exception as e:
                    print(f"❌ Could not retrieve bills: {e}")
            elif option == '3':
                bid = int(input("Bill No to delete: "))
                try:
                    billing.delete_bill(bid)
                except Exception as e:
                    print(f"❌ Failed to delete bill: {e}")
            elif option == '0':
                break
            else:
                print("⚠️ Invalid input.")
        except ValueError:
            print("⚠️ Invalid input type. Please enter the correct data format.")

# -------------------- Report Menu --------------------
def report_menu():
    while True:
        print_header("Medical Report Menu")
        items = [
            ["1", " Add Report"],
            ["2", " View Reports"],
            ["0", " Back"]
        ]
        print(tabulate(items, headers=["Option", "Action"], tablefmt="fancy_grid"))
        option = input("Enter option: ")
        try:
            if option == '1':
                pid = int(input("Patient ID: "))
                did = int(input("Doctor ID: "))
                diagnosis = input("Diagnosis: ")
                treatment = input("Treatment: ")
                prescription = input("Prescription: ")
                try:
                    report.add_report(pid, did, diagnosis, treatment, prescription)
                except Exception as e:
                    print(f"❌ Failed to add report: {e}")
            elif option == '2':
                pid = int(input("Enter Patient ID: "))
                try:
                    report.view_reports(patient_id=pid)
                except Exception as e:
                    print(f"❌ Could not retrieve reports: {e}")
            elif option == '0':
                break
            else:
                print("⚠️ Invalid input.")
        except ValueError:
            print("⚠️ Invalid input type. Please enter the correct data format.")

# -------------------- Feedback Menu --------------------
def feedback_menu():
    while True:
        print_header("Feedback Menu")
        items = [
            ["1", " Add Feedback"],
            ["2", " View Feedback"],
            ["0", " Back"]
        ]
        print(tabulate(items, headers=["Option", "Action"], tablefmt="fancy_grid"))
        option = input("Enter option: ")
        try:
            if option == '1':
                pid = int(input("Patient ID: "))
                comment = input("Comment: ")
                rating = int(input("Rating (1–5): "))
                if 1 <= rating <= 5:
                    try:
                        feedback.add_feedback(pid, comment, rating)
                    except Exception as e:
                        print(f"❌ Failed to add feedback: {e}")
                else:
                    print("⚠️ Rating must be between 1 and 5.")
            elif option == '2':
                try:
                    feedback.view_feedback()
                except Exception as e:
                    print(f"❌ Could not retrieve feedback: {e}")
            elif option == '0':
                break
            else:
                print("⚠️ Invalid input.")
        except ValueError:
            print("⚠️ Invalid input type. Please enter the correct data format.")

# -------------------- Role-based Menus --------------------
def admin_menu():
    while True:
        print_header("Admin Dashboard")
        items = [
            ["1", " Patient Menu"],
            ["2", " Doctor Menu"],
            ["3", " Appointment Menu"],
            ["4", "Medical Reports "],
            ["5", "Billing Menu "],
            ["6", " Feedback"],
            ["0", " Logout"]
        ]
        print(tabulate(items, headers=["Option", "Menu"], tablefmt="fancy_grid"))
        choice = input("Choose option: ").strip()
        if choice == '1':
            patient_menu()
        elif choice == '2':
            doctor_menu()
        elif choice == '3':
            appointment_menu()
        elif choice == '4':
            report_menu()
        elif choice == '5':
            billing_menu()
        elif choice == '6':
            feedback_menu()
        elif choice == '0':
            print("🔒 Logging out...")
            break
        else:
            print("⚠️ Invalid choice.")

def receptionist_menu():
    while True:
        print_header("Receptionist Dashboard")
        items = [
            ["1", " Patient Menu"],
            ["2", " View Doctors"],
            ["3", " Appointment Menu"],
            ["4", " Billing Menu"],
            ["5", "View Medical Reports"],
            ["0", " Logout"]
        ]
        print(tabulate(items, headers=["Option", "Menu"], tablefmt="fancy_grid"))
        choice = input("Choose option: ").strip()
        try:
            if choice == '1':
                patient_menu()
            elif choice == '2':
                try:
                    doctor.view_doctors()
                except Exception as e:
                    print(f"❌ Could not retrieve doctors: {e}")
            elif choice == '3':
                appointment_menu()
            elif choice == '4':
                billing_menu()
            elif choice == '5':
                pid = int(input("Enter Patient ID: "))
                try:
                    report.view_reports(patient_id=pid)
                except Exception as e:
                    print(f"❌ Could not retrieve reports: {e}")
            elif choice == '0':
                print("🔒 Logging out...")
                break
            else:
                print("⚠️ Invalid choice.")
        except ValueError:
            print("⚠️ Invalid input type. Please enter the correct data format.")

def patient_user_menu(pid):
    while True:
        print_header("Patient Portal")
        items = [
            ["1", "View My Reports"],
            ["2", "My Appointments"],
            ["3", "My Bills"],
            ["4", "Give Feedback"],
            ["0", "Logout"]
        ]
        print(tabulate(items, headers=["Option", "Action"], tablefmt="fancy_grid"))
        choice = input("Choose option: ").strip()

        try:
            if choice == '1':
                report.view_reports(patient_id=pid)
            elif choice == '2':
                appointment.view_appointments(role='patient', user_id=pid)
            elif choice == '3':
                billing.view_bills(role='patient', user_id=pid)
            elif choice == '4':
                feedback_menu()
            elif choice == '0':
                print("🔒 Logging out...")
                break
            else:
                print("⚠️ Invalid choice. Please try again.")
        except Exception as e:
            print(f"❌ Error occurred: {e}")

def doctor_user_menu():
    while True:
        print_header("Doctor Portal")
        items = [
            ["1", " View My Appointments"],
            ["2", " Add Medical Report"],
            ["3", " View Patient History"],
            ["4", " Edit My Reports"],
            ["0", " Logout"]
        ]
        print(tabulate(items, headers=["Option", "Action"], tablefmt="fancy_grid"))
        choice = input("Choose option: ").strip()

        try:
            if choice == '1':
                did = int(input("Enter your ID:"))
                try:
                    appointment.view_appointments(role='doctor', user_id=did)
                except Exception as e:
                    print(f"❌ Could not retrieve appointments: {e}")

            elif choice == '2':
                pid = int(input("Enter Patient ID: "))
                did = int(input("Enter your ID:"))
                diagnosis = input("Diagnosis: ")
                treatment = input("Treatment: ")
                prescription = input("Prescription: ")
                try:
                    report.add_report(pid,did, diagnosis, treatment, prescription)
                except Exception as e:
                    print(f"❌ Failed to add report: {e}")

            elif choice == '3':
                pid = int(input("Enter Patient ID: "))
                try:
                    report.view_reports(patient_id=pid)
                except Exception as e:
                    print(f"❌ Could not retrieve reports: {e}")

            elif choice == '4':
                try:
                    report_id = int(input("Enter Report ID to update: "))
                    new_diagnosis = input("New Diagnosis: ")
                    new_treatment = input("New Treatment: ")
                    new_prescription = input("New Prescription: ")
                    try:
                        report.update_report(report_id, new_diagnosis, new_treatment, new_prescription)
                    except Exception as e:
                        print(f"❌ Failed to update report: {e}")
                except ValueError:
                    print("⚠️ Invalid input type. Please enter the correct data format.")

            elif choice == '0':
                print("🔒 Logging out...")
                break
            else:
                print("⚠️ Invalid choice.")
        except Exception:
            print("⚠️ Unexpected error occurred.")

# -------------------- Main App --------------------
def main():
    create_tables()
    print_header("WELCOME TO HOSPITAL MANAGEMENT SYSTEM")

    while True:
        items = [
            ["1", " Login "],
            ["2", " Register "],
            ["0", " Exit "]
        ]
        print(tabulate(items, headers=["Option", "Action"], tablefmt="double_grid"))
        choice = input("Enter your choice: ").strip()

        if choice == '1':
            username = input("Username: ").strip()
            password = input("Password: ").strip()
            try:
                user = users.login(username, password)
            except Exception as e:
                print(f"❌ Login failed due to system error: {e}")
                continue

            if user:
                if user['role'] == 'admin':
                    admin_menu()
                elif user['role'] == 'receptionist':
                    receptionist_menu()
                elif user['role'] == 'patient':
                    patient_user_menu(user["linked_patient_id"])
                elif user['role'] == 'doctor':
                    doctor_user_menu()
                else:
                    print("⚠️ Unknown role. Contact administrator.")
            else:
                print("❌ Login failed. Try again.")

        elif choice == '2':
            try:
                users.register()
            except Exception as e:
                print(f"❌ Registration failed: {e}")

        elif choice == '0':
            print("👋 Exiting... Goodbye!")
            break

        else:
            print("⚠️ Invalid input. Try again.")

if __name__ == "__main__":
    main()