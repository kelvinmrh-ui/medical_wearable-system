import sqlite3
import uuid

# ----------------------------------
# Generate UNIQUE Patient ID
# ----------------------------------
patient_id = str(uuid.uuid4())

# ----------------------------------
# Connect to database
# ----------------------------------
conn = sqlite3.connect("database.db")
cursor = conn.cursor()

# ----------------------------------
# INSERT INTO PATIENTS TABLE
# ----------------------------------
cursor.execute("""
INSERT INTO patients (
    patient_id, full_name, sex, date_of_birth, height,
    nationality, email, phone_number, disability_status
) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
""", (
    patient_id,
    "David K",
    "Male",
    "2005-05-18",
    "5.6 ft",
    "Malawi",
    "kelvinmrh@gmail.com",
    "0881822702",
    "None"
))

# ----------------------------------
# INSERT INTO EMERGENCY INFO TABLE
# ----------------------------------
cursor.execute("""
INSERT INTO emergency_info (
    patient_id, blood_group, allergies, conditions,
    medications, next_of_kin, emergency_contacts,
    preferred_hospital
) VALUES (?, ?, ?, ?, ?, ?, ?, ?)
""", (
    patient_id,
    "UNKNOWN",
    "None",
    "None",
    "None",
    "Mphatso Mpando",
    "0992908903 / 0997243017 / 0881822702",
    "Mzuzu Central Hospital"
))

# ----------------------------------
# INSERT INTO QUALIFICATIONS TABLE
# ----------------------------------
cursor.execute("""
INSERT INTO qualifications (
    patient_id, institution, program, academic_level,
    registration_number, status
) VALUES (?, ?, ?, ?, ?, ?)
""", (
    patient_id,
    "Mzuzu University",
    "Parasitology and Disease Vector Control",
    "Level 2",
    "BPDVC1024",
    "Undergraduate Student"
))

# Save changes
conn.commit()
conn.close()

print("✅ Your data has been saved successfully!")
print("🆔 Your Patient ID is:", patient_id)
