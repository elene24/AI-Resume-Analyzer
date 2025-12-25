import os

# 1. Define the correct content for your real .env file
# (I've added your new key here for you)
content = """APP_ENV=development
PORT=8000
GEMINI_API_KEY=AIzaSyAJeV50XpSfQTlMUQ0RNe62KMrs7D0bRrk
DATABASE_URL=postgresql://dbuser:dbpassword@localhost:5432/ai_capstone_db
NEXT_PUBLIC_API_URL=http://localhost:8000
EMAIL_API_KEY=mailgun_test_abcdef1234567890
"""

# 2. Force delete the broken .env file if it exists
if os.path.exists(".env"):
    os.remove(".env")
    print("Deleted old broken .env file...")

# 3. Write the new file with strict UTF-8 encoding (Python friendly)
with open(".env", "w", encoding="utf-8") as f:
    f.write(content.strip())

print("✅ SUCCESS: New .env file created. You can now run your analyzer.")