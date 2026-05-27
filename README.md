# Automated Certificate Generator

## Overview

This project automatically generates and emails participation certificates for workshop attendees.

The system reads participant details from an Excel file and generates personalized certificates using a template image. It can then send the certificates directly to each participant's email.

## Features

* Generate certificates automatically from participant data
* Use a customizable certificate template
* Export certificates as images
* Automatically send certificates via email
* Works for workshops, events, and seminars

## Technologies Used

* Python
* Pandas
* Pillow (PIL)
* OpenPyXL
* SMTP for email automation

## Project Structure

certificate_project
│
├── generate_certificates.py
├── send_emails.py
├── certificate_template.png
├── data.xlsx
├── requirements.txt
├── README.md
└── certificates/

## How It Works

1. Store participant details in an Excel file
2. Run the certificate generation script
3. Certificates are generated automatically
4. Email script sends certificates to participants

## Installation

Clone the project and install dependencies:

pip install -r requirements.txt

## Run the Project

Generate certificates:

python generate_certificates.py

Send emails:

python send_emails.py

## Example Use Cases

* Workshops
* College events
* Hackathons
* Online courses
* Training sessions

## Future Improvements

* Add a graphical interface
* Upload participant lists via CSV
* Automatic email tracking
* Web-based certificate generator
