import streamlit as st
import pandas as pd


# =========================
# MediCare Page Configuration
# =========================

st.set_page_config(
    page_title="MediCare - Hospital Management System",
    page_icon="🏥",
    layout="wide",
    initial_sidebar_state="expanded"
)


# =========================
# Patient Class
# =========================
class Patient:
    def __init__(self, patient_id, name, age, gender, phone, blood_group, disease):
        self.patient_id = patient_id
        self.name = name
        self.age = age
        self.gender = gender
        self.phone = phone
        self.blood_group = blood_group
        self.disease = disease

    def get_details(self):
        return {
            "id": self.patient_id,
            "name": self.name,
            "age": self.age,
            "gender": self.gender,
            "phone": self.phone,
            "blood_group": self.blood_group,
            "disease": self.disease
        }


# =========================
# Doctor Class
# =========================
class Doctor:
    def __init__(self, doctor_id, name, specialization, phone):
        self.doctor_id = doctor_id
        self.name = name
        self.specialization = specialization
        self.phone = phone

    def get_details(self):
        return {
            "id": self.doctor_id,
            "name": self.name,
            "specialization": self.specialization,
            "phone": self.phone
        }


# =========================
# Appointment Class
# =========================
class Appointment:
    def __init__(self, appointment_id, patient_id, doctor_id, date, time, status):
        self.appointment_id = appointment_id
        self.patient_id = patient_id
        self.doctor_id = doctor_id
        self.date = date
        self.time = time
        self.status = status

    def cancel(self):
        self.status = "Cancelled"


# =========================
# Bill Class
# =========================
class Bill:
    def __init__(self, bill_id, patient_id, amount, description, status):
        self.bill_id = bill_id
        self.patient_id = patient_id
        self.amount = amount
        self.description = description
        self.status = status

    def mark_as_paid(self):
        self.status = "Paid"



#st.title("🏥 MediCare")
#st.subheader("Hospital Management System")

#st.write("Welcome to MediCare Hospital Management System")



# =========================
# CSV File Handling
# =========================

PATIENTS_FILE = "patients.csv"
DOCTORS_FILE = "doctors.csv"
APPOINTMENTS_FILE = "appointments.csv"
BILLS_FILE = "bills.csv"
DELETED_APPOINTMENTS_FILE = "deleted_appointments.csv"


def load_data(file_name, columns):
    try:
        return pd.read_csv(file_name)
    except FileNotFoundError:
        return pd.DataFrame(columns=columns)


def save_data(data, file_name):
    data.to_csv(file_name, index=False)


def get_next_id(data):
    if data.empty:
        return 1

    return int(data["id"].max()) + 1







# =========================
# Patient Management
# =========================

# =========================
# Register Patient
# =========================

def register_patient():

    st.header("🧑‍⚕️ Register Patient")
    st.caption("Add a new patient to the MediCare hospital system.")

    st.divider()

    # =========================
    # Patient Registration Form
    # =========================

    with st.form("register_patient_form"):

        st.subheader("📋 Patient Information")

        col1, col2 = st.columns(2)

        with col1:

            patient_id = st.number_input(
                "Patient ID",
                min_value=1,
                step=1
            )

            name = st.text_input(
                "Patient Name",
                placeholder="Enter patient's full name"
            )

            age = st.number_input(
                "Age",
                min_value=0,
                max_value=120,
                step=1
            )

            gender = st.selectbox(
                "Gender",
                [
                    "Select Gender",
                    "Male",
                    "Female",
                    "Other"
                ]
            )

        with col2:

            phone = st.text_input(
                "Phone Number",
                placeholder="Enter phone number"
            )

            blood_group = st.selectbox(
                "Blood Group",
                [
                    "Select Blood Group",
                    "A+",
                    "A-",
                    "B+",
                    "B-",
                    "AB+",
                    "AB-",
                    "O+",
                    "O-"
                ]
            )

            disease = st.text_input(
                "Disease / Condition",
                placeholder="Enter disease or medical condition"
            )

        st.divider()

        submitted = st.form_submit_button(
            "➕ Register Patient",
            use_container_width=True
        )

    # =========================
    # Process Registration
    # =========================

    if submitted:

        if not name.strip():

            st.error(
                "Please enter the patient's name."
            )

        elif gender == "Select Gender":

            st.error(
                "Please select the patient's gender."
            )

        elif not phone.strip():

            st.error(
                "Please enter the patient's phone number."
            )

        elif blood_group == "Select Blood Group":

            st.error(
                "Please select the patient's blood group."
            )

        elif not disease.strip():

            st.error(
                "Please enter the patient's disease or condition."
            )

        else:

            patients = load_data(
                PATIENTS_FILE,
                [
                    "id",
                    "name",
                    "age",
                    "gender",
                    "phone",
                    "blood_group",
                    "disease"
                ]
            )

            # =========================
            # Duplicate Patient ID
            # =========================

            if (
                not patients.empty
                and patient_id in patients["id"].values
            ):

                st.error(
                    "Patient ID already exists."
                )

            else:

                patient = Patient(
                    patient_id,
                    name.strip(),
                    age,
                    gender,
                    phone.strip(),
                    blood_group,
                    disease.strip()
                )

                new_patient = pd.DataFrame(
                    [{
                        "id": patient.patient_id,
                        "name": patient.name,
                        "age": patient.age,
                        "gender": patient.gender,
                        "phone": patient.phone,
                        "blood_group": patient.blood_group,
                        "disease": patient.disease
                    }]
                )

                patients = pd.concat(
                    [
                        patients,
                        new_patient
                    ],
                    ignore_index=True
                )

                save_data(
                    patients,
                    PATIENTS_FILE
                )

                st.success(
                    f"Patient '{patient.name}' registered successfully!"
                )



# =========================
# View Patients
# =========================

def view_patients():

    st.header("👥 Patient Records")
    st.caption("View all registered patients in the MediCare system.")

    patients = load_data(
        PATIENTS_FILE,
        [
            "id",
            "name",
            "age",
            "gender",
            "phone",
            "blood_group",
            "disease"
        ]
    )

    if patients.empty:

        st.info(
            "No patients registered yet. "
            "Please use 'Register Patient' to add a patient."
        )

        return

    # =========================
    # Patient Summary
    # =========================

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric(
            "👥 Total Patients",
            len(patients)
        )

    with col2:
        st.metric(
            "🩸 Blood Groups",
            patients["blood_group"].nunique()
        )

    with col3:
        st.metric(
            "📋 Records",
            len(patients)
        )

    st.divider()

    # =========================
    # Patient Table
    # =========================

    st.subheader("📋 Registered Patients")

    st.dataframe(
        patients,
        use_container_width=True,
        hide_index=True
    )

# =========================
# Search Patient
# =========================

def search_patient():

    st.header("🔎 Search Patient")
    st.caption("Find a registered patient using their ID or name.")

    st.divider()

    patients = load_data(
        PATIENTS_FILE,
        [
            "id",
            "name",
            "age",
            "gender",
            "phone",
            "blood_group",
            "disease"
        ]
    )

    if patients.empty:

        st.info(
            "No patients are registered yet."
        )

        return

    search_type = st.radio(
        "Search By",
        ["Patient ID", "Patient Name"],
        horizontal=True
    )

    st.divider()

    if search_type == "Patient ID":

        patient_id = st.number_input(
            "Enter Patient ID",
            min_value=1,
            step=1
        )

        search_clicked = st.button(
            "🔎 Search Patient",
            use_container_width=True
        )

        if search_clicked:

            result = patients[
                patients["id"] == patient_id
            ]

            if result.empty:

                st.warning(
                    "No patient found with this Patient ID."
                )

            else:

                st.success(
                    "Patient found successfully."
                )

                st.dataframe(
                    result,
                    use_container_width=True,
                    hide_index=True
                )

    else:

        patient_name = st.text_input(
            "Enter Patient Name",
            placeholder="Enter patient name"
        )

        search_clicked = st.button(
            "🔎 Search Patient",
            use_container_width=True
        )

        if search_clicked:

            if not patient_name.strip():

                st.warning(
                    "Please enter a patient name."
                )

            else:

                result = patients[
                    patients["name"]
                    .astype(str)
                    .str.contains(
                        patient_name.strip(),
                        case=False,
                        na=False
                    )
                ]

                if result.empty:

                    st.warning(
                        "No patient found with that name."
                    )

                else:

                    st.success(
                        f"{len(result)} patient record(s) found."
                    )

                    st.dataframe(
                        result,
                        use_container_width=True,
                        hide_index=True
                    )


# =========================
# Patient Details
# =========================

def patient_details():

    st.header("📄 Patient Details")
    st.caption("View complete information for a registered patient.")

    st.divider()

    patients = load_data(
        PATIENTS_FILE,
        [
            "id",
            "name",
            "age",
            "gender",
            "phone",
            "blood_group",
            "disease"
        ]
    )

    if patients.empty:

        st.info(
            "No patients are registered yet."
        )

        return

    patient_id = st.number_input(
        "Enter Patient ID",
        min_value=1,
        step=1
    )

    view_clicked = st.button(
        "📄 View Patient Details",
        use_container_width=True
    )

    if view_clicked:

        result = patients[
            patients["id"] == patient_id
        ]

        if result.empty:

            st.warning(
                "No patient found with this Patient ID."
            )

        else:

            patient = result.iloc[0]

            st.success(
                "Patient record found."
            )

            st.subheader(
                f"👤 {patient['name']}"
            )

            col1, col2 = st.columns(2)

            with col1:

                st.write(
                    f"**Patient ID:** {patient['id']}"
                )

                st.write(
                    f"**Age:** {patient['age']}"
                )

                st.write(
                    f"**Gender:** {patient['gender']}"
                )

                st.write(
                    f"**Phone:** {patient['phone']}"
                )

            with col2:

                st.write(
                    f"**Blood Group:** {patient['blood_group']}"
                )

                st.write(
                    f"**Disease / Condition:** {patient['disease']}"
                )


# =========================
# Add Doctor
# =========================

def add_doctor():

    st.header("👨‍⚕️ Add Doctor")
    st.caption("Register a new doctor in the MediCare hospital system.")

    st.divider()

    with st.form("add_doctor_form"):

        st.subheader("📋 Doctor Information")

        col1, col2 = st.columns(2)

        with col1:

            doctor_id = st.number_input(
                "Doctor ID",
                min_value=1,
                step=1
            )

            name = st.text_input(
                "Doctor Name",
                placeholder="Enter doctor's full name"
            )

        with col2:

            specialization = st.text_input(
                "Specialization",
                placeholder="e.g. Cardiology, Neurology"
            )

            phone = st.text_input(
                "Phone Number",
                placeholder="Enter doctor's phone number"
            )

        st.divider()

        submitted = st.form_submit_button(
            "➕ Add Doctor",
            use_container_width=True
        )

    if submitted:

        if not name.strip():

            st.error(
                "Please enter the doctor's name."
            )

        elif not specialization.strip():

            st.error(
                "Please enter the doctor's specialization."
            )

        elif not phone.strip():

            st.error(
                "Please enter the doctor's phone number."
            )

        else:

            doctors = load_data(
                DOCTORS_FILE,
                [
                    "id",
                    "name",
                    "specialization",
                    "phone"
                ]
            )

            if (
                not doctors.empty
                and doctor_id in doctors["id"].values
            ):

                st.error(
                    "Doctor ID already exists."
                )

            else:

                doctor = Doctor(
                    doctor_id,
                    name.strip(),
                    specialization.strip(),
                    phone.strip()
                )

                new_doctor = pd.DataFrame(
                    [{
                        "id": doctor.doctor_id,
                        "name": doctor.name,
                        "specialization": doctor.specialization,
                        "phone": doctor.phone
                    }]
                )

                doctors = pd.concat(
                    [
                        doctors,
                        new_doctor
                    ],
                    ignore_index=True
                )

                save_data(
                    doctors,
                    DOCTORS_FILE
                )

                st.success(
                    f"Doctor '{doctor.name}' added successfully!"
                )


# =========================
# View Doctors
# =========================

def view_doctors():

    st.header("👨‍⚕️ Doctor Records")
    st.caption("View all registered doctors in the MediCare system.")

    st.divider()

    doctors = load_data(
        DOCTORS_FILE,
        [
            "id",
            "name",
            "specialization",
            "phone"
        ]
    )

    if doctors.empty:

        st.info(
            "No doctors registered yet. "
            "Please use 'Add Doctor' to register a doctor."
        )

        return

    col1, col2 = st.columns(2)

    with col1:
        st.metric(
            "👨‍⚕️ Total Doctors",
            len(doctors)
        )

    with col2:
        st.metric(
            "🩺 Specializations",
            doctors["specialization"].nunique()
        )

    st.divider()

    st.subheader("📋 Registered Doctors")

    st.dataframe(
        doctors,
        use_container_width=True,
        hide_index=True
    )


# =========================
# Search Doctor
# =========================

def search_doctor():

    st.header("🔎 Search Doctor")
    st.caption("Find a registered doctor using their ID or name.")

    st.divider()

    doctors = load_data(
        DOCTORS_FILE,
        [
            "id",
            "name",
            "specialization",
            "phone"
        ]
    )

    if doctors.empty:

        st.info(
            "No doctors are registered yet."
        )

        return

    search_type = st.radio(
        "Search By",
        ["Doctor ID", "Doctor Name"],
        horizontal=True
    )

    st.divider()

    if search_type == "Doctor ID":

        doctor_id = st.number_input(
            "Enter Doctor ID",
            min_value=1,
            step=1
        )

        search_clicked = st.button(
            "🔎 Search Doctor",
            use_container_width=True
        )

        if search_clicked:

            result = doctors[
                doctors["id"] == doctor_id
            ]

            if result.empty:

                st.warning(
                    "No doctor found with this Doctor ID."
                )

            else:

                st.success(
                    "Doctor found successfully."
                )

                st.dataframe(
                    result,
                    use_container_width=True,
                    hide_index=True
                )

    else:

        doctor_name = st.text_input(
            "Enter Doctor Name",
            placeholder="Enter doctor name"
        )

        search_clicked = st.button(
            "🔎 Search Doctor",
            use_container_width=True
        )

        if search_clicked:

            if not doctor_name.strip():

                st.warning(
                    "Please enter a doctor name."
                )

            else:

                result = doctors[
                    doctors["name"]
                    .astype(str)
                    .str.contains(
                        doctor_name.strip(),
                        case=False,
                        na=False
                    )
                ]

                if result.empty:

                    st.warning(
                        "No doctor found with that name."
                    )

                else:

                    st.success(
                        f"{len(result)} doctor record(s) found."
                    )

                    st.dataframe(
                        result,
                        use_container_width=True,
                        hide_index=True
                    )


# =========================
# Book Appointment
# =========================

def book_appointment():

    st.header("📅 Book Appointment")
    st.caption(
        "Schedule an appointment for a registered patient."
    )

    st.divider()

    patients = load_data(
        PATIENTS_FILE,
        [
            "id",
            "name",
            "age",
            "gender",
            "phone",
            "blood_group",
            "disease"
        ]
    )

    doctors = load_data(
        DOCTORS_FILE,
        [
            "id",
            "name",
            "specialization",
            "phone"
        ]
    )

    # =========================
    # Patient Availability
    # =========================

    if patients.empty:
        st.warning(
            "No patients are registered. "
            "Register a patient before booking an appointment."
        )
        return

    # =========================
    # Doctor Availability
    # =========================

    if doctors.empty:
        st.warning(
            "No doctors are registered. "
            "Add a doctor before booking an appointment."
        )
        return

    # =========================
    # Create Patient Labels
    # =========================

    patient_labels = {}

    for _, row in patients.iterrows():

        patient_labels[row["id"]] = (
            str(row["id"])
            + " - "
            + str(row["name"])
        )

    # =========================
    # Create Doctor Labels
    # =========================

    doctor_labels = {}

    for _, row in doctors.iterrows():

        doctor_labels[row["id"]] = (
        "Dr. "
        + str(row["name"])
        + " — "
        + str(row["specialization"])
    )

    # =========================
    # Appointment Form
    # =========================

    with st.form("appointment_form"):

        st.subheader("📋 Appointment Information")

        # =========================
        # Appointment ID
        # =========================

        appointment_id = st.number_input(
            "Appointment ID",
            min_value=1,
            step=1
        )

        # =========================
        # Patient Selection
        # =========================

        patient_options = [None] + patients["id"].tolist()

        selected_patient = st.selectbox(
            "Patient",
            patient_options,
            format_func=lambda patient_id: (
                "Select a patient"
                if patient_id is None
                else patient_labels[patient_id]
            )
        )

        # =========================
        # Doctor Selection
        # =========================

        doctor_options = [None] + doctors["id"].tolist()

        selected_doctor = st.selectbox(
            "Doctor",
            doctor_options,
            format_func=lambda doctor_id: (
                "Select a doctor"
                if doctor_id is None
                else doctor_labels[doctor_id]
            )
        )

        # =========================
        # Date and Time
        # =========================

        col1, col2 = st.columns(2)

        with col1:

            appointment_date = st.date_input(
                "Date"
            )

        with col2:

            appointment_time = st.time_input(
                "Time"
            )

        st.divider()

        # =========================
        # Submit Button
        # =========================

        submitted = st.form_submit_button(
            "📅 Book Appointment",
            use_container_width=True
        )

    # =========================
    # Form Validation
    # =========================

    if submitted:

        # =========================
        # Patient Validation
        # =========================

        if selected_patient is None:

            st.error(
                "Please select a patient."
            )

        # =========================
        # Doctor Validation
        # =========================

        elif selected_doctor is None:

            st.error(
                "Please select a doctor."
            )

        else:

            appointments = load_data(
                APPOINTMENTS_FILE,
                [
                    "id",
                    "patient_id",
                    "doctor_id",
                    "date",
                    "time",
                    "status"
                ]
            )

            # =========================
            # Duplicate Appointment ID
            # =========================

            if (
                not appointments.empty
                and appointment_id in appointments["id"].values
            ):

                st.error(
                    "Appointment ID already exists."
                )

            else:

                # =========================
                # Create Appointment
                # =========================

                appointment = Appointment(
                    appointment_id,
                    selected_patient,
                    selected_doctor,
                    str(appointment_date),
                    str(appointment_time),
                    "Booked"
                )

                new_appointment = pd.DataFrame(
                    [
                        {
                            "id": appointment.appointment_id,
                            "patient_id": appointment.patient_id,
                            "doctor_id": appointment.doctor_id,
                            "date": appointment.date,
                            "time": appointment.time,
                            "status": appointment.status
                        }
                    ]
                )

                appointments = pd.concat(
                    [
                        appointments,
                        new_appointment
                    ],
                    ignore_index=True
                )

                save_data(
                    appointments,
                    APPOINTMENTS_FILE
                )

                # =========================
                # Success Information
                # =========================

                patient_name = patient_labels[selected_patient]

                doctor_name = doctor_labels[selected_doctor]

                st.success(
                    "Appointment booked successfully!"
                )

                st.info(
                    "Appointment "
                    + str(appointment_id)
                    + " booked for "
                    + patient_name
                    + " with "
                    + doctor_name
                    + " on "
                    + str(appointment_date)
                    + " at "
                    + str(appointment_time)
                    + "."
                )



# =========================
# View Appointments
# =========================

def view_appointments():

    st.header("📅 Appointment Records")
    st.caption(
        "View, manage and monitor appointments in the MediCare system."
    )

    st.divider()

    # =========================
    # Load Appointments
    # =========================

    appointments = load_data(
        APPOINTMENTS_FILE,
        [
            "id",
            "patient_id",
            "doctor_id",
            "date",
            "time",
            "status"
        ]
    )

    # =========================
    # Load Doctors
    # =========================

    doctors = load_data(
        DOCTORS_FILE,
        [
            "id",
            "name",
            "specialization",
            "phone"
        ]
    )

    # =========================
    # Load Deleted Appointments
    # =========================

    deleted_appointments = load_data(
        DELETED_APPOINTMENTS_FILE,
        [
            "id",
            "patient_id",
            "doctor_id",
            "date",
            "time",
            "status"
        ]
    )

    # =========================
    # Empty Appointment Check
    # =========================

    if appointments.empty:

        st.info(
            "No appointments have been booked yet. "
            "Please use 'Book Appointment' to schedule one."
        )

        return

    # =========================
    # Doctor Name Mapping
    # =========================

    doctor_names = {}

    if not doctors.empty:

        for _, row in doctors.iterrows():

            doctor_names[row["id"]] = (
                "Dr. " + str(row["name"])
            )

    # =========================
    # Add Doctor Name
    # =========================

    appointments["doctor_name"] = appointments[
        "doctor_id"
    ].map(doctor_names)

    appointments["doctor_name"] = appointments[
        "doctor_name"
    ].fillna("Unknown Doctor")

    # =========================
    # Appointment Statistics
    # =========================

    total_appointments = len(appointments)

    booked_appointments = len(
        appointments[
            appointments["status"] == "Booked"
        ]
    )

    cancelled_appointments = len(
        appointments[
            appointments["status"] == "Cancelled"
        ]
    )

    col1, col2, col3 = st.columns(3)

    with col1:

        st.metric(
            "📅 Total Appointments",
            total_appointments
        )

    with col2:

        st.metric(
            "✅ Booked",
            booked_appointments
        )

    with col3:

        st.metric(
            "❌ Cancelled",
            cancelled_appointments
        )

    st.divider()

    # =========================
    # Current Appointment Table
    # =========================

    st.subheader("📋 Appointment Schedule")

    current_table = appointments[
        [
            "id",
            "patient_id",
            "doctor_name",
            "date",
            "time",
            "status"
        ]
    ].copy()

    current_table.columns = [
        "Appointment ID",
        "Patient ID",
        "Doctor",
        "Date",
        "Time",
        "Status"
    ]

    st.dataframe(
        current_table,
        use_container_width=True,
        hide_index=True
    )

    st.divider()

    # =========================
    # Cancelled Appointment Management
    # =========================

    st.subheader("🗑️ Cancelled Appointment Management")

    cancelled_current = appointments[
        appointments["status"] == "Cancelled"
    ].copy()

    col1, col2 = st.columns(2)

    # =========================
    # Delete Cancelled Appointments
    # =========================

    with col1:

        if cancelled_current.empty:

            st.info(
                "There are no cancelled appointments to delete."
            )

        else:

            if st.button(
                "🗑️ Delete Cancelled Appointments",
                use_container_width=True
            ):

                # Move cancelled appointments to archive
                deleted_appointments = pd.concat(
                    [
                        deleted_appointments,
                        cancelled_current[
                            [
                                "id",
                                "patient_id",
                                "doctor_id",
                                "date",
                                "time",
                                "status"
                            ]
                        ]
                    ],
                    ignore_index=True
                )

                # Remove duplicate appointment records
                deleted_appointments = deleted_appointments.drop_duplicates(
                    subset=["id"],
                    keep="last"
                )

                # Save deleted appointments
                save_data(
                    deleted_appointments,
                    DELETED_APPOINTMENTS_FILE
                )

                # Keep only non-cancelled appointments
                appointments = appointments[
                    appointments["status"] != "Cancelled"
                ].copy()

                # Remove doctor_name before saving
                appointments_to_save = appointments[
                    [
                        "id",
                        "patient_id",
                        "doctor_id",
                        "date",
                        "time",
                        "status"
                    ]
                ]

                save_data(
                    appointments_to_save,
                    APPOINTMENTS_FILE
                )

                st.success(
                    "Cancelled appointments have been deleted "
                    "from the current schedule and moved to the archive."
                )

                st.rerun()

    # =========================
    # View Deleted Appointments
    # =========================

    with col2:

        if st.button(
            "🗃️ View Deleted Cancelled Appointments",
            use_container_width=True
        ):

            st.session_state[
                "show_deleted_appointments"
            ] = True

    # =========================
    # Deleted Appointment Archive
    # =========================

    if st.session_state.get(
        "show_deleted_appointments",
        False
    ):

        st.divider()

        st.subheader(
            "🗃️ Deleted Cancelled Appointments"
        )

        if deleted_appointments.empty:

            st.info(
                "No deleted cancelled appointments are available."
            )

        else:

            deleted_table = deleted_appointments.copy()

            deleted_table["doctor_name"] = deleted_table[
                "doctor_id"
            ].map(doctor_names)

            deleted_table["doctor_name"] = deleted_table[
                "doctor_name"
            ].fillna("Unknown Doctor")

            deleted_table = deleted_table[
                [
                    "id",
                    "patient_id",
                    "doctor_name",
                    "date",
                    "time",
                    "status"
                ]
            ]

            deleted_table.columns = [
                "Appointment ID",
                "Patient ID",
                "Doctor",
                "Date",
                "Time",
                "Status"
            ]

            st.dataframe(
                deleted_table,
                use_container_width=True,
                hide_index=True
            )

    st.divider()

    # =========================
    # Prepare Date and Time
    # =========================

    appointment_check = appointments.copy()

    appointment_check["datetime"] = pd.to_datetime(
        appointment_check["date"].astype(str)
        + " "
        + appointment_check["time"].astype(str),
        errors="coerce"
    )

    current_datetime = pd.Timestamp.now()

    # =========================
    # Delayed Appointments
    # =========================

    delayed_appointments = appointment_check[
        (appointment_check["status"] == "Booked")
        & (
            appointment_check["datetime"]
            < current_datetime
        )
    ].copy()

    # =========================
    # Future Appointments
    # =========================

    future_appointments = appointment_check[
        (appointment_check["status"] == "Booked")
        & (
            appointment_check["datetime"]
            >= current_datetime
        )
    ].copy()

    # Add Doctor Names
    delayed_appointments["doctor_name"] = (
        delayed_appointments["doctor_id"]
        .map(doctor_names)
        .fillna("Unknown Doctor")
    )

    future_appointments["doctor_name"] = (
        future_appointments["doctor_id"]
        .map(doctor_names)
        .fillna("Unknown Doctor")
    )

    # =========================
    # Delayed & Future Section
    # =========================

    st.subheader("⏰ Appointment Status")

    col1, col2 = st.columns(2)

    # =========================
    # Delayed Appointments
    # =========================

    with col1:

        st.markdown("### ⏰ Delayed Appointments")

        delayed_table = delayed_appointments[
            [
                "id",
                "patient_id",
                "doctor_name",
                "date",
                "time"
            ]
        ].copy()

        delayed_table.columns = [
            "Appointment ID",
            "Patient ID",
            "Doctor",
            "Date",
            "Time"
        ]

        if delayed_table.empty:

            st.success(
                "No delayed appointments."
            )

        else:

            st.dataframe(
                delayed_table,
                use_container_width=True,
                hide_index=True
            )

    # =========================
    # Future Appointments
    # =========================

    with col2:

        st.markdown("### 📅 Future Appointments")

        future_table = future_appointments[
            [
                "id",
                "patient_id",
                "doctor_name",
                "date",
                "time"
            ]
        ].copy()

        future_table.columns = [
            "Appointment ID",
            "Patient ID",
            "Doctor",
            "Date",
            "Time"
        ]

        if future_table.empty:

            st.info(
                "No future appointments."
            )

        else:

            st.dataframe(
                future_table,
                use_container_width=True,
                hide_index=True
            )

            
# =========================
# Cancel Appointment
# =========================

def cancel_appointment():

    st.header("❌ Cancel Appointment")
    st.caption(
        "Cancel an existing appointment without deleting its record."
    )

    st.divider()

    appointments = load_data(
        APPOINTMENTS_FILE,
        [
            "id",
            "patient_id",
            "doctor_id",
            "date",
            "time",
            "status"
        ]
    )

    if appointments.empty:

        st.info(
            "No appointments are available."
        )

        return

    # =========================
    # Get Active Appointments
    # =========================

    active_appointments = appointments[
        appointments["status"].astype(str).str.lower() == "booked"
    ]

    if active_appointments.empty:

        st.info(
            "There are no currently booked appointments to cancel."
        )

        return

    st.subheader("📅 Select Appointment")

    # =========================
    # Create Appointment Labels
    # =========================

    appointment_labels = {
        row["id"]: (
            f"Appointment {row['id']} | "
            f"Patient {row['patient_id']} | "
            f"Doctor {row['doctor_id']} | "
            f"{row['date']} {row['time']}"
        )
        for _, row in active_appointments.iterrows()
    }

    appointment_options = [
        None
    ] + list(appointment_labels.keys())

    selected_appointment = st.selectbox(
        "Appointment",
        appointment_options,
        format_func=lambda appointment_id: (
            "Select an appointment"
            if appointment_id is None
            else appointment_labels[appointment_id]
        )
    )

    st.divider()

    # =========================
    # Cancel Button
    # =========================

    cancel_clicked = st.button(
        "❌ Cancel Appointment",
        use_container_width=True
    )

    if cancel_clicked:

        if selected_appointment is None:

            st.error(
                "Please select an appointment."
            )

        else:

            appointments.loc[
                appointments["id"] == selected_appointment,
                "status"
            ] = "Cancelled"

            save_data(
                appointments,
                APPOINTMENTS_FILE
            )

            st.success(
                f"Appointment {selected_appointment} "
                "has been cancelled successfully."
            )



# =========================
# Create Bill
# =========================

def create_bill():

    st.header("💰 Create Bill")
    st.caption(
        "Generate a new bill for a registered patient."
    )

    st.divider()

    patients = load_data(
        PATIENTS_FILE,
        [
            "id",
            "name",
            "age",
            "gender",
            "phone",
            "blood_group",
            "disease"
        ]
    )

    # =========================
    # Patient Availability
    # =========================

    if patients.empty:

        st.warning(
            "No patients are registered. "
            "Register a patient before creating a bill."
        )

        return

    # =========================
    # Create Patient Labels
    # =========================

    patient_labels = {}

    for _, row in patients.iterrows():

        patient_labels[row["id"]] = (
            str(row["id"])
            + " - "
            + str(row["name"])
        )

    # =========================
    # Bill Form
    # =========================

    with st.form("bill_form"):

        st.subheader("🧾 Bill Information")

        # =========================
        # Bill ID
        # =========================

        bill_id = st.number_input(
            "Bill ID",
            min_value=1,
            step=1
        )

        # =========================
        # Patient Selection
        # =========================

        patient_options = [
            None
        ] + patients["id"].tolist()

        selected_patient = st.selectbox(
            "Patient",
            patient_options,
            format_func=lambda patient_id: (
                "Select a patient"
                if patient_id is None
                else patient_labels[patient_id]
            )
        )

        # =========================
        # Amount
        # =========================

        amount = st.number_input(
            "Amount (₹)",
            min_value=0.0,
            step=100.0,
            format="%.2f"
        )

        # =========================
        # Description
        # =========================

        description = st.text_input(
            "Description",
            placeholder="Enter bill description"
        )

        st.divider()

        # =========================
        # Submit
        # =========================

        submitted = st.form_submit_button(
            "💰 Create Bill",
            use_container_width=True
        )

    # =========================
    # Validation
    # =========================

    if submitted:

        # =========================
        # Patient Validation
        # =========================

        if selected_patient is None:

            st.error(
                "Please select a patient."
            )

        # =========================
        # Description Validation
        # =========================

        elif not description.strip():

            st.error(
                "Bill description is required."
            )

        # =========================
        # Amount Validation
        # =========================

        elif amount < 0:

            st.error(
                "Bill amount cannot be negative."
            )

        else:

            bills = load_data(
                BILLS_FILE,
                [
                    "id",
                    "patient_id",
                    "amount",
                    "description",
                    "status"
                ]
            )

            # =========================
            # Duplicate Bill ID
            # =========================

            if (
                not bills.empty
                and bill_id in bills["id"].values
            ):

                st.error(
                    "Bill ID already exists."
                )

            else:

                # =========================
                # Create Bill Object
                # =========================

                bill = Bill(
                    bill_id,
                    selected_patient,
                    amount,
                    description.strip(),
                    "Pending"
                )

                new_bill = pd.DataFrame(
                    [
                        {
                            "id": bill.bill_id,
                            "patient_id": bill.patient_id,
                            "amount": bill.amount,
                            "description": bill.description,
                            "status": bill.status
                        }
                    ]
                )

                bills = pd.concat(
                    [
                        bills,
                        new_bill
                    ],
                    ignore_index=True
                )

                save_data(
                    bills,
                    BILLS_FILE
                )

                # =========================
                # Success
                # =========================

                st.success(
                    "Bill created successfully!"
                )

                st.info(
                    "Bill "
                    + str(bill_id)
                    + " created for "
                    + patient_labels[selected_patient]
                    + " | Amount: ₹"
                    + format(float(amount), ".2f")
                    + " | Status: Pending"
                )


                
# =========================
# View Bills
# =========================

def view_bills():

    st.header("📋 View Bills")
    st.caption(
        "Review all hospital bills and their payment status."
    )

    st.divider()

    bills = load_data(
        BILLS_FILE,
        [
            "id",
            "patient_id",
            "amount",
            "description",
            "status"
        ]
    )

    if bills.empty:

        st.info(
            "No bills available."
        )

        return

    patients = load_data(
        PATIENTS_FILE,
        [
            "id",
            "name",
            "age",
            "gender",
            "phone",
            "blood_group",
            "disease"
        ]
    )

    patient_names = dict(
        zip(
            patients["id"],
            patients["name"]
        )
    )

    display_bills = bills.copy()

    display_bills["patient"] = (
        display_bills["patient_id"]
        .map(patient_names)
    )

    display_bills = display_bills[
        [
            "id",
            "patient",
            "amount",
            "description",
            "status"
        ]
    ]

    display_bills["amount"] = (
        display_bills["amount"]
        .apply(lambda value: f"₹{float(value):,.2f}")
    )

    display_bills.columns = [
        "Bill ID",
        "Patient",
        "Amount",
        "Description",
        "Status"
    ]

    st.dataframe(
        display_bills,
        use_container_width=True,
        hide_index=True
    )

    st.divider()

    # =========================
    # Billing Summary
    # =========================

    total_amount = bills["amount"].sum()

    paid_bills = bills[
        bills["status"] == "Paid"
    ]

    pending_bills = bills[
        bills["status"] == "Pending"
    ]

    col1, col2, col3 = st.columns(3)

    with col1:

        st.metric(
            "💰 Total Amount",
            f"₹{float(total_amount):,.2f}"
        )

    with col2:

        st.metric(
            "✅ Paid Bills",
            len(paid_bills)
        )

    with col3:

        st.metric(
            "⏳ Pending Bills",
            len(pending_bills)
        )


# =========================
# Mark Bill as Paid
# =========================

def mark_bill_paid():

    st.header("💳 Mark Bill as Paid")
    st.caption(
        "Update a pending bill after payment has been received."
    )

    st.divider()

    bills = load_data(
        BILLS_FILE,
        [
            "id",
            "patient_id",
            "amount",
            "description",
            "status"
        ]
    )

    if bills.empty:

        st.info(
            "No bills available."
        )

        return

    # =========================
    # Pending Bills
    # =========================

    pending_bills = bills[
        bills["status"] == "Pending"
    ]

    if pending_bills.empty:

        st.success(
            "There are no pending bills."
        )

        return

    # =========================
    # Load Patients
    # =========================

    patients = load_data(
        PATIENTS_FILE,
        [
            "id",
            "name",
            "age",
            "gender",
            "phone",
            "blood_group",
            "disease"
        ]
    )

    # =========================
    # Patient Labels
    # =========================

    patient_names = dict(
        zip(
            patients["id"],
            patients["name"]
        )
    )

    # =========================
    # Bill Labels
    # =========================

    bill_labels = {}

    for _, row in pending_bills.iterrows():

        patient_name = patient_names.get(
            row["patient_id"],
            "Unknown Patient"
        )

        bill_labels[row["id"]] = (
            "Bill "
            + str(row["id"])
            + " - "
            + str(patient_name)
        )

    # =========================
    # Select Bill
    # =========================

    st.subheader("🧾 Select Pending Bill")

    bill_ids = pending_bills["id"].tolist()

    selected_bill_id = st.selectbox(
        "Pending Bill",
        bill_ids,
        format_func=lambda bill_id: bill_labels[bill_id]
    )

    # =========================
    # Selected Bill
    # =========================

    selected_bill = pending_bills[
        pending_bills["id"] == selected_bill_id
    ]

    if not selected_bill.empty:

        bill_row = selected_bill.iloc[0]

        st.divider()

        col1, col2 = st.columns(2)

        with col1:

            st.write(
                "**Patient**"
            )

            st.write(
                patient_names.get(
                    bill_row["patient_id"],
                    "Unknown Patient"
                )
            )

        with col2:

            st.write(
                "**Bill Amount**"
            )

            st.write(
                f"₹{float(bill_row['amount']):,.2f}"
            )

        st.write(
            "**Description**"
        )

        st.write(
            str(bill_row["description"])
        )

        st.write(
            "**Status**"
        )

        st.warning(
            "⏳ Pending"
        )

        st.divider()

        # =========================
        # Mark as Paid
        # =========================

        if st.button(
            "✅ Mark as Paid",
            use_container_width=True
        ):

            index = bills[
                bills["id"] == selected_bill_id
            ].index[0]

            bill = Bill(
                bills.loc[index, "id"],
                bills.loc[index, "patient_id"],
                bills.loc[index, "amount"],
                bills.loc[index, "description"],
                bills.loc[index, "status"]
            )

            bill.mark_as_paid()

            bills.loc[
                index,
                "status"
            ] = bill.status

            save_data(
                bills,
                BILLS_FILE
            )

            st.success(
                "Bill marked as Paid successfully!"
            )




# =========================
# Dashboard
# =========================

def dashboard():

    # =========================
    # Dashboard Header
    # =========================

    st.title("🏥 MediCare")
    st.subheader("Hospital Management System")
    st.caption("A simple and organized hospital administration dashboard.")

    st.divider()

    # =========================
    # Load Data
    # =========================

    patients = load_data(
        PATIENTS_FILE,
        [
            "id",
            "name",
            "age",
            "gender",
            "phone",
            "blood_group",
            "disease"
        ]
    )

    doctors = load_data(
        DOCTORS_FILE,
        [
            "id",
            "name",
            "specialization",
            "phone"
        ]
    )

    appointments = load_data(
        APPOINTMENTS_FILE,
        [
            "id",
            "patient_id",
            "doctor_id",
            "date",
            "time",
            "status"
        ]
    )

    bills = load_data(
        BILLS_FILE,
        [
            "id",
            "patient_id",
            "amount",
            "description",
            "status"
        ]
    )

    # =========================
    # Calculate Statistics
    # =========================

    total_patients = len(patients)
    total_doctors = len(doctors)
    total_appointments = len(appointments)
    total_bills = len(bills)

    pending_bills = 0

    if not bills.empty:
        pending_bills = len(
            bills[bills["status"] == "Pending"]
        )

    # =========================
    # Dashboard Heading
    # =========================

    st.header("📊 Dashboard")
    st.caption("Overview of the current hospital records")

    # =========================
    # Statistics
    # =========================

    col1, col2, col3, col4, col5 = st.columns(5)

    with col1:
        st.metric(
            "👥 Patients",
            total_patients
        )

    with col2:
        st.metric(
            "👨‍⚕️ Doctors",
            total_doctors
        )

    with col3:
        st.metric(
            "📅 Appointments",
            total_appointments
        )

    with col4:
        st.metric(
            "💰 Bills",
            total_bills
        )

    with col5:
        st.metric(
            "⏳ Pending Bills",
            pending_bills
        )

    # =========================
    # Quick Overview
    # =========================

    st.divider()

    st.subheader("📋 Quick Overview")

    overview_col1, overview_col2 = st.columns(2)

    with overview_col1:

        st.markdown("### 👥 Patient & Doctor Overview")

        st.write(
            f"**Registered Patients:** {total_patients}"
        )

        st.write(
            f"**Available Doctors:** {total_doctors}"
        )

    with overview_col2:

        st.markdown("### 📅 Appointment & Billing Overview")

        st.write(
            f"**Total Appointments:** {total_appointments}"
        )

        st.write(
            f"**Total Bills:** {total_bills}"
        )

        st.write(
            f"**Pending Bills:** {pending_bills}"
        )


# =========================
# Reports
# =========================

def reports():

    st.header("📊 Hospital Reports")
    st.caption(
        "Overview of patients, doctors, appointments, and billing records."
    )

    st.divider()

    # =========================
    # Load Data
    # =========================

    patients = load_data(
        PATIENTS_FILE,
        [
            "id",
            "name",
            "age",
            "gender",
            "phone",
            "blood_group",
            "disease"
        ]
    )

    doctors = load_data(
        DOCTORS_FILE,
        [
            "id",
            "name",
            "specialization",
            "phone"
        ]
    )

    appointments = load_data(
        APPOINTMENTS_FILE,
        [
            "id",
            "patient_id",
            "doctor_id",
            "date",
            "time",
            "status"
        ]
    )

    bills = load_data(
        BILLS_FILE,
        [
            "id",
            "patient_id",
            "amount",
            "description",
            "status"
        ]
    )

    # =========================
    # Hospital Summary
    # =========================

    total_patients = len(patients)
    total_doctors = len(doctors)
    total_appointments = len(appointments)
    total_bills = len(bills)

    pending_bills = 0
    paid_bills = 0
    total_billing_amount = 0.0

    if not bills.empty:

        pending_bills = len(
            bills[bills["status"] == "Pending"]
        )

        paid_bills = len(
            bills[bills["status"] == "Paid"]
        )

        total_billing_amount = pd.to_numeric(
            bills["amount"],
            errors="coerce"
        ).fillna(0).sum()

    # =========================
    # Summary Cards
    # =========================

    st.subheader("🏥 Hospital Summary")

    col1, col2, col3, col4 = st.columns(4)

    with col1:

        st.metric(
            "👥 Patients",
            total_patients
        )

    with col2:

        st.metric(
            "👨‍⚕️ Doctors",
            total_doctors
        )

    with col3:

        st.metric(
            "📅 Appointments",
            total_appointments
        )

    with col4:

        st.metric(
            "💰 Total Bills",
            total_bills
        )

    st.divider()

    # =========================
    # Patients Reports
    # =========================

    st.subheader("👥 Patient Reports")

    col1, col2 = st.columns(2)

    # =========================
    # Patients by Gender
    # =========================

    with col1:

        st.markdown("**Gender Distribution**")

        if patients.empty:

            st.info(
                "No patient data available."
            )

        else:

            gender_report = (
                patients["gender"]
                .value_counts()
                .reset_index()
            )

            gender_report.columns = [
                "Gender",
                "Number of Patients"
            ]

            st.dataframe(
                gender_report,
                use_container_width=True,
                hide_index=True
            )

    # =========================
    # Patients by Blood Group
    # =========================

    with col2:

        st.markdown("**Blood Group Distribution**")

        if patients.empty:

            st.info(
                "No patient data available."
            )

        else:

            blood_group_report = (
                patients["blood_group"]
                .value_counts()
                .reset_index()
            )

            blood_group_report.columns = [
                "Blood Group",
                "Number of Patients"
            ]

            st.dataframe(
                blood_group_report,
                use_container_width=True,
                hide_index=True
            )

    st.divider()

    # =========================
    # Doctor Reports
    # =========================

    st.subheader("👨‍⚕️ Doctor Reports")

    if doctors.empty:

        st.info(
            "No doctor data available."
        )

    else:

        specialization_report = (
            doctors["specialization"]
            .value_counts()
            .reset_index()
        )

        specialization_report.columns = [
            "Specialization",
            "Number of Doctors"
        ]

        st.dataframe(
            specialization_report,
            use_container_width=True,
            hide_index=True
        )

    st.divider()

    # =========================
    # Appointment Reports
    # =========================

    st.subheader("📅 Appointment Reports")

    if appointments.empty:

        st.info(
            "No appointment data available."
        )

    else:

        appointment_report = (
            appointments["status"]
            .value_counts()
            .reset_index()
        )

        appointment_report.columns = [
            "Status",
            "Number of Appointments"
        ]

        st.dataframe(
            appointment_report,
            use_container_width=True,
            hide_index=True
        )

    st.divider()

    # =========================
    # Billing Reports
    # =========================

    st.subheader("💰 Billing Reports")

    col1, col2, col3 = st.columns(3)

    with col1:

        st.metric(
            "✅ Paid Bills",
            paid_bills
        )

    with col2:

        st.metric(
            "⏳ Pending Bills",
            pending_bills
        )

    with col3:

        st.metric(
            "💵 Total Billing Amount",
            f"₹{float(total_billing_amount):,.2f}"
        )



# =========================
# Download CSV Data
# =========================

def download_data():

    st.header("📥 Download CSV Data")
    st.caption(
        "Download hospital records stored in CSV files."
    )

    st.divider()

    # =========================
    # Patient Data
    # =========================

    patients = load_data(
        PATIENTS_FILE,
        [
            "id",
            "name",
            "age",
            "gender",
            "phone",
            "blood_group",
            "disease"
        ]
    )

    st.subheader("👥 Patient Data")

    st.write(
        "Download the complete list of registered patients."
    )

    st.download_button(
        label="📥 Download Patients CSV",
        data=patients.to_csv(index=False),
        file_name="patients.csv",
        mime="text/csv",
        use_container_width=True
    )

    st.divider()

    # =========================
    # Doctor Data
    # =========================

    doctors = load_data(
        DOCTORS_FILE,
        [
            "id",
            "name",
            "specialization",
            "phone"
        ]
    )

    st.subheader("👨‍⚕️ Doctor Data")

    st.write(
        "Download the complete list of registered doctors."
    )

    st.download_button(
        label="📥 Download Doctors CSV",
        data=doctors.to_csv(index=False),
        file_name="doctors.csv",
        mime="text/csv",
        use_container_width=True
    )

    st.divider()

    # =========================
    # Appointment Data
    # =========================

    appointments = load_data(
        APPOINTMENTS_FILE,
        [
            "id",
            "patient_id",
            "doctor_id",
            "date",
            "time",
            "status"
        ]
    )

    st.subheader("📅 Appointment Data")

    st.write(
        "Download all appointment records."
    )

    st.download_button(
        label="📥 Download Appointments CSV",
        data=appointments.to_csv(index=False),
        file_name="appointments.csv",
        mime="text/csv",
        use_container_width=True
    )

    st.divider()

    # =========================
    # Billing Data
    # =========================

    bills = load_data(
        BILLS_FILE,
        [
            "id",
            "patient_id",
            "amount",
            "description",
            "status"
        ]
    )

    st.subheader("💰 Billing Data")

    st.write(
        "Download all hospital billing records."
    )

    st.download_button(
        label="📥 Download Bills CSV",
        data=bills.to_csv(index=False),
        file_name="bills.csv",
        mime="text/csv",
        use_container_width=True
    )



# =========================
# Application Menu
# =========================

# =========================
# Sidebar Branding
# =========================

st.sidebar.title("🏥 MediCare")
st.sidebar.caption("Hospital Management System")

st.sidebar.divider()


# =========================
# Navigation
# =========================

st.sidebar.markdown("### 🧭 Navigation")

menu = st.sidebar.selectbox(
    "Select Module",
    [
        "📊 Dashboard",
        "👥 Patient Management",
        "👨‍⚕️ Doctor Management",
        "📅 Appointment Management",
        "💰 Billing",
        "📈 Reports",
        "📥 Download CSV Data"
    ],
    key="main_navigation"
)


# =========================
# Dashboard
# =========================

if menu == "📊 Dashboard":

    dashboard()


# =========================
# Patient Management
# =========================

elif menu == "👥 Patient Management":

    patient_option = st.sidebar.selectbox(
        "Patient Management",
        [
            "Register Patient",
            "View Patients",
            "Search Patient",
            "Patient Details"
        ],
        key="patient_navigation"
    )

    if patient_option == "Register Patient":
        register_patient()

    elif patient_option == "View Patients":
        view_patients()

    elif patient_option == "Search Patient":
        search_patient()

    elif patient_option == "Patient Details":
        patient_details()


# =========================
# Doctor Management
# =========================

elif menu == "👨‍⚕️ Doctor Management":

    doctor_option = st.sidebar.selectbox(
        "Doctor Management",
        [
            "Add Doctor",
            "View Doctors",
            "Search Doctor"
        ],
        key="doctor_navigation"
    )

    if doctor_option == "Add Doctor":
        add_doctor()

    elif doctor_option == "View Doctors":
        view_doctors()

    elif doctor_option == "Search Doctor":
        search_doctor()


# =========================
# Appointment Management
# =========================

elif menu == "📅 Appointment Management":

    appointment_option = st.sidebar.selectbox(
        "Appointment Management",
        [
            "Book Appointment",
            "View Appointments",
            "Cancel Appointment"
        ],
        key="appointment_navigation"
    )

    if appointment_option == "Book Appointment":
        book_appointment()

    elif appointment_option == "View Appointments":
        view_appointments()

    elif appointment_option == "Cancel Appointment":
        cancel_appointment()


# =========================
# Billing
# =========================

elif menu == "💰 Billing":

    billing_option = st.sidebar.selectbox(
        "Billing",
        [
            "Create Bill",
            "View Bills",
            "Mark Bill as Paid"
        ],
        key="billing_navigation"
    )

    if billing_option == "Create Bill":
        create_bill()

    elif billing_option == "View Bills":
        view_bills()

    elif billing_option == "Mark Bill as Paid":
        mark_bill_paid()


# =========================
# Reports
# =========================

elif menu == "📈 Reports":

    reports()


# =========================
# Download CSV Data
# =========================

elif menu == "📥 Download CSV Data":

    download_data()


# =========================
# Sidebar Footer
# =========================

st.sidebar.divider()

st.sidebar.markdown(
    """
    <div style="
        text-align: center;
        padding: 12px 5px;
        font-size: 11px;
        opacity: 0.65;
        line-height: 1.6;
    ">
        <b>MediCare</b><br>
        Hospital Management System<br><br>
        Patient • Doctor • Appointment • Billing
    </div>
    """,
    unsafe_allow_html=True
)