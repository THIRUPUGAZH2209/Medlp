# 💊 MEDLP – Smart Medication Management System

## 📌 Project Overview

MEDLP is a Smart Medication Management System designed to simplify the process of managing doctor-prescribed medications.

The application provides separate interfaces for doctors and patients. Doctors can enter patient details, select medicines from a medicine catalogue, and create prescriptions with dosage, medication timing, and food instructions.

Patients can use their registered phone numbers to view their assigned medication schedules, including morning, afternoon, and night medicines.

The main goal of MEDLP is to help patients follow their prescribed medication schedules and make medication management more organized.

## 🎯 Objectives

- Provide separate Doctor and Patient interfaces.
- Simplify the process of creating and managing prescriptions.
- Maintain a medicine catalogue for easy medicine selection.
- Display patient-specific medication schedules.
- Show doctor-entered dosage and food instructions.
- Organize medicines based on morning, afternoon, and night schedules.
- Provide a simple and user-friendly healthcare interface.

## ✨ Key Features

### 🩺 Doctor Portal
- Doctor dashboard.
- Enter patient details.
- Identify patients using their phone numbers.
- Search and select medicines.
- Add doctor-prescribed dosage.
- Specify medication timing.
- Add before-food or after-food instructions.
- Set prescription start and end dates.
- View prescription records.

### 👤 Patient Portal
- Patient-specific medication schedule.
- View prescribed medicines using a registered phone number.
- Morning, afternoon, and night medication sections.
- View dosage and food instructions.
- Mark medicines as taken in the demonstration interface.

### 💊 Medicine Catalogue
- Medicine search interface.
- Medicine selection for prescriptions.
- Integration-ready structure for an existing medicine dataset.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| HTML5 | Web page structure |
| CSS3 | Website styling and responsive design |
| JavaScript | Interactive features |
| Python | Planned application development |
| Streamlit | Planned interactive application interface |
| Pandas | Medicine dataset processing |

## 🏗️ System Workflow

1. The doctor opens the Doctor Portal.
2. The doctor enters the patient's details and phone number.
3. The doctor selects a medicine from the catalogue.
4. The doctor enters the prescribed dosage, timing, and food instructions.
5. The prescription is assigned to the patient's phone number.
6. The patient opens the Patient Portal.
7. The patient enters their registered phone number.
8. The assigned medication schedule is displayed.

## 📂 Project Structure

```text
MEDLP/
│
├── medlp.html
├── README.md
│
├── medicine_dataset.csv
├── medicine_cleaned.csv
├── medicine_preprocessed.csv
│
├── app.py
├── nlp_app.py
│
├── database/
├── services/
├── assets/
└── pages/
```

## 🚀 How to Run

### Option 1: Run the HTML Prototype

1. Clone the repository:

```bash
git clone YOUR_REPOSITORY_URL
```

2. Open the project folder.
3. Open `medlp.html` in a web browser.

Alternatively, use the VS Code Live Server extension.

### Option 2: Planned Streamlit Application

Install the required libraries:

```bash
pip install streamlit pandas scikit-learn
```

Run the application:

```bash
streamlit run app.py
```

## 🔮 Future Enhancements

- Secure doctor and patient authentication.
- Database integration for persistent prescription storage.
- Email and SMS medication reminders.
- Automated daily medication notifications.
- NLP-based medicine information search.
- TF-IDF and Cosine Similarity for medicine-related text search.
- Patient medication history.
- Responsive mobile application.
- Improved privacy and access controls.

## ⚠️ Disclaimer

MEDLP is an educational prototype developed for academic and demonstration purposes.

It is not a medical diagnosis or prescription recommendation system. Medication dosage, timing, and food instructions must be entered according to the treating doctor's prescription. The application must not independently generate or modify medical instructions.

The current HTML prototype does not provide real authentication or secure patient-data storage. It must not be used with real patient information.

## 👨‍💻 Project Category

**Healthcare Technology | Natural Language Processing | Web Application Development**

## 📄 License

This project is developed for educational purposes.
