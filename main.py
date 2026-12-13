import json
from classifier import classify_email

with open("sample_emails.py") as f:
    emails = json.load(f)

for email in emails:
    classification = classify_email(email)
    print(f"Email from {email['from']} classified as urgent: {classification['urgent']}. Reason: {classification['reason']}")
