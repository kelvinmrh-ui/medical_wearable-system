import sqlite3

# Connect to database (it will be created automatically)
conn = sqlite3.connect("database.db")
cursor = conn.cursor()

# -------------------------------
# PATIENTS TABLE
# -------------------------------
cursor.execute("""
CREATE TABLE IF NOT EXISTS patients (
    patient_id TEXT PRIMARY KEY,
    full_name TEXT,
    sex TEXT,
    date_of_birth TEXT,
    height TEXT,
    nationality TEXT,
    email TEXT,
    phone_number TEXT,
    disability_status TEXT
)
""")

# -------------------------------
# EMERGENCY INFORMATION TABLE
# -------------------------------
cursor.execute("""
CREATE TABLE IF NOT EXISTS emergency_info (
    patient_id TEXT,
    blood_group TEXT,
    allergies TEXT,
    conditions TEXT,
    medications TEXT,
    next_of_kin TEXT,
    emergency_contacts TEXT,
    preferred_hospital TEXT,
    FOREIGN KEY (patient_id) REFERENCES patients(patient_id)
)
""")

# -------------------------------
# QUALIFICATIONS TABLE
# -------------------------------
cursor.execute("""
CREATE TABLE IF NOT EXISTS qualifications (
    patient_id TEXT,
    institution TEXT,
    program TEXT,
    academic_level TEXT,
    registration_number TEXT,
    status TEXT,
    FOREIGN KEY (patient_id) REFERENCES patients(patient_id)
)
""")

# Save and close
conn.commit()
conn.close()

print("✅ Database and tables created successfully!")
