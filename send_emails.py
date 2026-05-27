import pandas as pd
import smtplib
from email.message import EmailMessage
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

EMAIL_ADDRESS = os.getenv("EMAIL_ADDRESS")
EMAIL_PASSWORD = os.getenv("EMAIL_PASSWORD")

# Load data
data = pd.read_excel("participants.xlsx")


def send_email(to_email, name, workshop, filepath):
    msg = EmailMessage()
    msg['Subject'] = "Your Participation Certificate"
    msg['From'] = EMAIL_ADDRESS
    msg['To'] = to_email

    msg.set_content(f"""
Hello {name},

Thank you for attending the Masterclass on {workshop}. We hope that this Masterclass adds some value to your life, and you have learnt something that would help you in your career.

Please find the attachment to get your certificate of participation. We also request you kindly share the certificate on your LinkedIn profile and tag us.

Thank You,
Tech Team
""")

    # Attach certificate
    with open(filepath, 'rb') as f:
        file_data = f.read()
        file_name = os.path.basename(filepath)

    msg.add_attachment(file_data, maintype='image', subtype='png', filename=file_name)

    # Send email
    with smtplib.SMTP_SSL('smtp.gmail.com', 465) as smtp:
        smtp.login(EMAIL_ADDRESS, EMAIL_PASSWORD)
        smtp.send_message(msg)


# Loop through participants
for index, row in data.iterrows():

    name = str(row['Name']).strip()
    email = str(row['Email']).strip()
    workshop = str(row['Workshop name']).strip()

    filename = name.replace(" ", "_") + ".png"
    filepath = os.path.join("certificates", filename)

    # send email
    send_email(email, name, workshop, filepath)

print("All emails sent successfully!")