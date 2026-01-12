import qrcode
import os

# -----------------------------
# Your personal info
# -----------------------------
patient_name = "DavidKelvin"  # Must match DB full_name exactly

# -----------------------------
# Public URL for permanent website
# -----------------------------
public_url = "https://davidkelvin-emergency.onrender.com"  # Replace with your deployed URL
emergency_url = f"{public_url}/DavidKelvin"

# -----------------------------
# Save QR Code
# -----------------------------
os.makedirs("static/qr_codes", exist_ok=True)
file_path = f"static/qr_codes/{patient_name}.png"

qr = qrcode.make(emergency_url)
qr.save(file_path)

print("✅ QR Code generated!")
print("🔗 Emergency URL:", emergency_url)
print("🖼 QR Code saved at:", file_path)
