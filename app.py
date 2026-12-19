
import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="MEDLP | Smart Medication",
    page_icon="💊",
    layout="wide"
)

# -------------------------------
# SESSION STATE
# -------------------------------

if "role" not in st.session_state:
    st.session_state.role = None

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if "prescriptions" not in st.session_state:
    st.session_state.prescriptions = [
        {
            "patient_phone": "9876543210",
            "medicine": "Demo Medicine",
            "dosage": "As prescribed",
            "time": "Morning",
            "food": "After food",
            "start": "2026-12-19",
            "end": "2026-12-25"
        }
    ]

# -------------------------------
# PREMIUM DESIGN
# -------------------------------

st.markdown("""
<style>
.stApp {
    background: #101827;
    color: #F5F5F5;
}

.main-title {
    color: #E6C779;
    font-size: 42px;
    font-weight: 800;
}

.subtitle {
    color: #AAB5C5;
    font-size: 16px;
}

div.stButton > button {
    background: #D6B66F;
    color: #101827;
    border-radius: 10px;
    border: none;
    font-weight: 700;
    min-height: 42px;
}

div.stButton > button:hover {
    background: #F0D99C;
    color: #101827;
}

[data-testid="stMetric"] {
    background: #1D2939;
    padding: 18px;
    border-radius: 12px;
}

</style>
""", unsafe_allow_html=True)


def header():
    st.markdown(
        '<div class="main-title">💊 MEDLP</div>',
        unsafe_allow_html=True
    )
    st.markdown(
        '<div class="subtitle">'
        'Smart Medication Management System'
        '</div>',
        unsafe_allow_html=True
    )
    st.divider()


def logout():
    st.session_state.logged_in = False
    st.session_state.role = None
    st.rerun()


# -------------------------------
# MEDICINE CATALOGUE
# -------------------------------

@st.cache_data
def load_medicines():

    try:
        df = pd.read_csv("medicine_cleaned.csv")

        if "name" in df.columns:
            return sorted(
                df["name"].dropna().astype(str).unique().tolist()
            )

    except (FileNotFoundError, pd.errors.ParserError):
        pass

    return [
        "Paracetamol",
        "Metformin",
        "Cetirizine",
        "Amoxicillin"
    ]


medicines = load_medicines()

# -------------------------------
# LOGIN PAGE
# -------------------------------

if not st.session_state.logged_in:

    header()

    st.markdown(
        "<h2 style='text-align:center;color:#E6C779;'>"
        "Welcome to MEDLP"
        "</h2>",
        unsafe_allow_html=True
    )

    st.markdown(
        "<p style='text-align:center;color:#AAB5C5;'>"
        "Choose your account to continue"
        "</p>",
        unsafe_allow_html=True
    )

    st.write("")

    col1, col2 = st.columns(2)

    with col1:
        with st.container(border=True):
            st.markdown("## 🩺")
            st.subheader("Doctor Portal")
            st.write(
                "Manage patients, select medicines "
                "and create prescriptions."
            )

            if st.button("Continue as Doctor",
                         key="doctor_btn",
                         use_container_width=True):

                st.session_state.role = "doctor"
                st.rerun()

    with col2:
        with st.container(border=True):
            st.markdown("## 👤")
            st.subheader("Patient Portal")
            st.write(
                "View your daily medication schedule "
                "and prescription details."
            )

            if st.button("Continue as Patient",
                         key="patient_btn",
                         use_container_width=True):

                st.session_state.role = "patient"
                st.rerun()

    st.divider()

    # Login form after role selection

    if st.session_state.role:

        role = st.session_state.role

        st.subheader(f"{role.title()} Login")

        with st.form("login_form"):

            if role == "doctor":
                identifier = st.text_input(
                    "Email address",
                    placeholder="doctor@medlp.com"
                )
            else:
                identifier = st.text_input(
                    "Patient phone number",
                    placeholder="Enter registered phone number"
                )

            password = st.text_input(
                "Password",
                type="password"
            )

            submit = st.form_submit_button(
                "Login",
                use_container_width=True
            )

            if submit:

                # DEMO ONLY - no real authentication

                if role == "doctor":

                    if (identifier == "doctor@medlp.com"
                            and password == "medlp123"):

                        st.session_state.logged_in = True
                        st.rerun()

                    else:
                        st.error("Invalid demo doctor credentials.")

                else:

                    if (identifier == "9876543210"
                            and password == "patient123"):

                        st.session_state.patient_phone = identifier
                        st.session_state.logged_in = True
                        st.rerun()

                    else:
                        st.error("Invalid demo patient credentials.")

        if st.button("Back to role selection"):
            st.session_state.role = None
            st.rerun()

    st.info(
        "College demonstration only. "
        "Demo login credentials are shown below."
    )

    st.code("""
Doctor:
Email: doctor@medlp.com
Password: medlp123

Patient:
Phone: 9876543210
Password: patient123
""")

# -------------------------------
# DOCTOR DASHBOARD
# -------------------------------

elif st.session_state.role == "doctor":

    header()

    st.sidebar.title("Doctor Portal")
    st.sidebar.write("Welcome, Demo Doctor")

    page = st.sidebar.radio(
        "Navigation",
        ["Dashboard", "Add Prescription", "Patient Records"]
    )

    if st.sidebar.button("Logout"):
        logout()

    if page == "Dashboard":

        st.title("Doctor Dashboard")

        total = len(st.session_state.prescriptions)
        patients = len(set(
            p["patient_phone"]
            for p in st.session_state.prescriptions
        ))

        c1, c2, c3 = st.columns(3)

        c1.metric("Prescriptions", total)
        c2.metric("Patients", patients)
        c3.metric("Medicine Catalogue", len(medicines))

        st.subheader("Recent Prescriptions")

        st.dataframe(
            pd.DataFrame(st.session_state.prescriptions),
            use_container_width=True
        )

    elif page == "Add Prescription":

        st.title("Create Patient Prescription")

        with st.form("prescription_form"):

            phone = st.text_input(
                "Patient Phone Number",
                placeholder="10-digit phone number"
            )

            medicine = st.selectbox(
                "Select Medicine",
                medicines
            )

            dosage = st.text_input(
                "Dosage",
                placeholder="Enter exact doctor-prescribed dosage"
            )

            timing = st.selectbox(
                "Medication Timing",
                ["Morning", "Afternoon", "Night"]
            )

            food = st.selectbox(
                "Food Instruction",
                [
                    "Before food",
                    "After food",
                    "With food",
                    "Not specified"
                ]
            )

            start = st.date_input("Start Date")
            end = st.date_input("End Date")

            save = st.form_submit_button(
                "Save Prescription",
                use_container_width=True
            )

            if save:

                if len(phone) != 10 or not phone.isdigit():
                    st.error("Enter a valid 10-digit phone number.")

                elif not dosage.strip():
                    st.error("Enter the prescribed dosage.")

                elif end < start:
                    st.error("End date cannot be before start date.")

                else:

                    st.session_state.prescriptions.append({
                        "patient_phone": phone,
                        "medicine": medicine,
                        "dosage": dosage,
                        "time": timing,
                        "food": food,
                        "start": str(start),
                        "end": str(end)
                    })

                    st.success("Demo prescription added successfully!")

    elif page == "Patient Records":

        st.title("Patient Records")

        records = pd.DataFrame(
            st.session_state.prescriptions
        )

        st.dataframe(
            records,
            use_container_width=True
        )

# -------------------------------
# PATIENT DASHBOARD
# -------------------------------

elif st.session_state.role == "patient":

    header()

    st.sidebar.title("Patient Portal")
    st.sidebar.write("Welcome, Demo Patient")

    if st.sidebar.button("Logout"):
        logout()

    phone = st.session_state.patient_phone

    records = pd.DataFrame(
        st.session_state.prescriptions
    )

    if not records.empty:

        records = records[
            records["patient_phone"] == phone
        ]

    st.title("My Medication Dashboard")

    st.caption(f"Registered phone number: {phone}")

    if records.empty:

        st.info("No prescriptions found for this patient.")

    else:

        st.subheader("Today's Medication Schedule")

        for period in ["Morning", "Afternoon", "Night"]:

            st.markdown(f"### 🌞 {period}")

            daily = records[records["time"] == period]

            if daily.empty:
                st.write("No medicine scheduled in this period.")

            else:

                for _, medicine in daily.iterrows():

                    with st.container(border=True):

                        st.subheader(
                            f"💊 {medicine['medicine']}"
                        )

                        st.write(
                            f"**Dosage:** {medicine['dosage']}"
                        )

                        st.write(
                            f"**Food instruction:** {medicine['food']}"
                        )

                        st.write(
                            f"**Prescription period:** "
                            f"{medicine['start']} to {medicine['end']}"
                        )

                        st.checkbox(
                            "Mark as taken (demo only)",
                            key=f"{medicine['medicine']}_{period}"
                        )

st.divider()

st.caption(
    "MEDLP | Smart Medication Management System | "
    "Educational Prototype"
)
