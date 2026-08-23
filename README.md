# MediCare - Hospital Management System

## Project Overview

MediCare is a simple Hospital Management System developed using Python, Streamlit, Pandas, and CSV files.

The application provides a user-friendly interface for managing patients, doctors, appointments, and billing records.

All application data is stored in CSV files, making the system simple and easy to manage.

---

## Features

### 1. Dashboard

The dashboard provides an overview of the hospital system.

It displays:

- Total Patients
- Total Doctors
- Total Appointments
- Total Bills
- Pending Bills

---

### 2. Patient Management

The Patient Management module provides:

- Register Patient
- View Patients
- Search Patient
- Patient Details

Patient information includes:

- Patient ID
- Name
- Age
- Gender
- Phone
- Blood Group
- Disease

---

### 3. Doctor Management

The Doctor Management module provides:

- Add Doctor
- View Doctors
- Search Doctor

Doctor information includes:

- Doctor ID
- Name
- Specialization
- Phone

---

### 4. Appointment Management

The Appointment Management module provides:

- Book Appointment
- View Appointments
- Cancel Appointment

Appointments contain:

- Appointment ID
- Patient ID
- Doctor ID
- Date
- Time
- Status

Appointment statuses include:

- Booked
- Cancelled

---

### 5. Billing

The Billing module provides:

- Create Bill
- View Bills
- Mark Bill as Paid

Billing information includes:

- Bill ID
- Patient ID
- Amount
- Description
- Status

Bill statuses include:

- Pending
- Paid

---

### 6. Reports

The Reports section provides:

- Patients by Gender
- Patients by Blood Group
- Doctors by Specialization
- Appointment Status
- Paid Bills
- Pending Bills
- Total Billing Amount

---

### 7. Search

The application provides search functionality for:

- Patients
- Doctors

Search can be performed using relevant patient or doctor information.

---

### 8. Data Storage

The application uses CSV files for persistent data storage.

The following files are used:

- `patients.csv`
- `doctors.csv`
- `appointments.csv`
- `bills.csv`

---

### 9. CSV Download

Users can download the current hospital records as CSV files.

Available downloads:

- Patients CSV
- Doctors CSV
- Appointments CSV
- Bills CSV

---

## Validation

The application includes basic validation such as:

- Duplicate Patient ID checking
- Duplicate Doctor ID checking
- Duplicate Appointment ID checking
- Duplicate Bill ID checking
- Required patient selection
- Required doctor selection
- Required bill description
- Bill amount validation
- Appointment validation

---

## Technologies Used

The project uses only the technologies specified for the project:

- Python
- Streamlit
- Pandas
- CSV

---

## Project Structure

```text
MediCare/
│
├── app.py
│
├── patients.csv
├── doctors.csv
├── appointments.csv
├── bills.csv
│
├── requirements.txt
│
└── README.md