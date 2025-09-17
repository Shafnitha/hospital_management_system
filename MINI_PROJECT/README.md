



HOSPITAL MANAGEMENT SYSTEM

A Python-based Hospital Management System with role-based access for Admin, Doctors, Receptionists, and Patients.  
It supports patient registration, doctor management, appointment scheduling, medical reports, billing, and feedback – all in a menu-driven CLI interface

-----------------------------------------------------------------------------------------------------------------------------------------------

Features
- User Authentication with roles:
- Admin: Full access (patients, doctors, appointments, reports, bills, feedback).
- Receptionist: Manage patients, appointments, billing, view doctors & reports.
- Doctor: View appointments, add/edit reports, view patient history.
- Patient: View own reports, appointments, bills, give feedback.


- Patients: Add, view, update, delete records.
- Doctors: Add, view, update, delete records.
- Appointments: Schedule, reschedule, cancel.
- Billing: Generate and manage bills with status tracking.
- Reports: Medical reports with diagnosis, treatment, prescriptions.
- Feedback: Collect and view patient feedback.
- Role-based Menus for a secure workflow.

-----------------------------------------------------------------------------------------------------------------------------------------------

Tech Stack
- Language: Python 3.8+
- Database: SQLite (default) or MySQL
- Libraries:
  - [tabulate](https://pypi.org/project/tabulate/) – for table formatting

--------------------------------------------------------------------------------------------------------------------------------------------------

Installation & Setup

1. Clone the repository:
   ```bash
   git clone https://github.com/your-username/hospital-management-system.git
   cd hospital-management-system
