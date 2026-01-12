from flask import Flask, render_template, request, redirect, session
import mysql.connector
from werkzeug.security import generate_password_hash, check_password_hash

app = Flask(__name__)
app.secret_key = "your_secret_key_here"

# -----------------------------
# Database connection
# -----------------------------
import os

def get_db():
    return mysql.connector.connect(
        host=os.environ.get("DB_HOST"),
        user=os.environ.get("DB_USER"),
        password=os.environ.get("DB_PASSWORD"),
        database=os.environ.get("DB_NAME")
    )


# -----------------------------
# Redirect root URL to emergency
# -----------------------------
@app.route("/")
def root_redirect():
    return redirect("/DavidKelvin")

# -----------------------------
# Emergency page (public)
# -----------------------------
@app.route("/<patient_name>")
def emergency(patient_name):
    db = get_db()
    cursor = db.cursor(dictionary=True)

    cursor.execute("""
        SELECT p.full_name, p.sex, p.date_of_birth, p.height,
               e.next_of_kin, e.emergency_contacts, e.preferred_hospital,
               e.blood_group, p.email, p.phone_number
        FROM patients p
        JOIN emergency_info e ON p.patient_id = e.patient_id
        WHERE p.full_name = %s
    """, (patient_name,))
    data = cursor.fetchone()
    db.close()

    if not data:
        return "Patient not found", 404

    qr_path = f"/static/qr_codes/{patient_name}.png"
    return render_template("emergency.html", data=data, qr_path=qr_path)

# -----------------------------
# Login page
# -----------------------------
@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        email = request.form["email"]
        password = request.form["password"]

        db = get_db()
        cursor = db.cursor(dictionary=True)
        cursor.execute("SELECT * FROM patients WHERE email=%s", (email,))
        user = cursor.fetchone()
        db.close()

        if user and check_password_hash(user["password"], password):
            session["user_id"] = user["patient_id"]
            return redirect("/private")
        else:
            return "Invalid credentials"

    return render_template("login.html")

# -----------------------------
# Private profile (login required)
# -----------------------------
@app.route("/private")
def private():
    if "user_id" not in session:
        return redirect("/login")

    patient_id = session["user_id"]
    db = get_db()
    cursor = db.cursor(dictionary=True)
    cursor.execute("""
        SELECT p.full_name, p.sex, p.date_of_birth, p.height,
               p.nationality, p.email, p.phone_number,
               q.program AS program, q.institution AS institution,
               q.academic_level AS academic_level, q.registration_number AS registration_number,
               q.status AS status
        FROM patients p
        JOIN qualifications q ON p.patient_id = q.patient_id
        WHERE p.patient_id = %s
    """, (patient_id,))
    data = cursor.fetchone()
    db.close()

    return render_template("private.html", data=data)

# -----------------------------
# Edit personal info
# -----------------------------
@app.route("/edit", methods=["GET", "POST"])
def edit_profile():
    if "user_id" not in session:
        return redirect("/login")

    patient_id = session["user_id"]
    db = get_db()
    cursor = db.cursor(dictionary=True)

    if request.method == "POST":
        full_name = request.form["full_name"]
        phone = request.form["phone"]
        email = request.form["email"]
        height = request.form["height"]

        cursor.execute("""
            UPDATE patients
            SET full_name=%s, phone_number=%s, email=%s, height=%s
            WHERE patient_id=%s
        """, (full_name, phone, email, height, patient_id))

        db.commit()
        db.close()
        return redirect("/private")

    cursor.execute("SELECT * FROM patients WHERE patient_id=%s", (patient_id,))
    data = cursor.fetchone()
    db.close()

    return render_template("edit.html", data=data)

# -----------------------------
# Delete account
# -----------------------------
@app.route("/delete")
def delete_account():
    if "user_id" not in session:
        return redirect("/login")

    patient_id = session["user_id"]
    db = get_db()
    cursor = db.cursor()

    cursor.execute("DELETE FROM emergency_info WHERE patient_id=%s", (patient_id,))
    cursor.execute("DELETE FROM qualifications WHERE patient_id=%s", (patient_id,))
    cursor.execute("DELETE FROM patients WHERE patient_id=%s", (patient_id,))

    db.commit()
    db.close()
    session.clear()
    return "Account deleted successfully"

# -----------------------------
# Run Flask app
# -----------------------------
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
