from flask import Flask, render_template, request
import smtplib
from email.message import EmailMessage
import os
from dotenv import load_dotenv

# load environment variables from .env file
load_dotenv()

app = Flask(__name__)

EMAIL_ADDRESS = os.getenv("EMAIL_ADDRESS")
EMAIL_PASSWORD = os.getenv("EMAIL_PASSWORD")

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/subscribe", methods=["POST"])
def subscribe():
    name = request.form["name"]
    email = request.form["email"]

    try:
        msg = EmailMessage()
        msg["Subject"] = "🎓 Exam Alert Portal Subscription"
        msg["From"] = EMAIL_ADDRESS
        msg["To"] = email

        msg.set_content(f"""
Hi {name},

You have successfully subscribed to Exam Alert Portal.

You will receive updates about:
- Government Exams
- Private Exams

Regards,
Exam Alert Team
""")

        with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
            server.login(EMAIL_ADDRESS, EMAIL_PASSWORD)
            server.send_message(msg)

        return "Subscribed successfully! Check your email."

    except Exception as e:
        return f"Email sending failed: {e}"

if __name__ == "__main__":
    app.run(debug=True)

