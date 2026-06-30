import smtplib
import random
import time
from email.message import EmailMessage


def email_verification(receiver_email, expiry_seconds=180):
    SMTP_SERVER = "smtp.gmail.com"
    SMTP_PORT = 587

    SENDER_EMAIL =
    EMAIL_PASSWORD =   # App password

    # Generate verification code and expiry time
    verification_code = random.randint(100000, 999999)
    expiry_time = time.time() + expiry_seconds

    # Create email
    msg = EmailMessage()
    msg["Subject"] = "Your Verification Code"
    msg["From"] = SENDER_EMAIL
    msg["To"] = receiver_email
    msg.set_content(f"""
Hello,

Your verification code is: {verification_code}

This code will expire in {expiry_seconds // 60} minutes.

Thank you.
""")

    # Send email
    try:
        with smtplib.SMTP(SMTP_SERVER, SMTP_PORT) as server:
            server.starttls()
            server.login(SENDER_EMAIL, EMAIL_PASSWORD)
            server.send_message(msg)

        print("✅ Verification code sent successfully!")

    except Exception as e:
        print("❌ Failed to send email:", e)
        return False

    # Verify code
    user_code = input("Enter the verification code: ")

    if time.time() > expiry_time:
        print("❌ Code expired.")
        return False
    elif user_code == str(verification_code):
        print("✅ Verification successful!")
        return True
    else:
        print("❌ Invalid verification code.")
        return False


# Example usage
email = input("Enter your email address: ")
email_verification(email)
