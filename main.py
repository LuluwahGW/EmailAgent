import json
from classifier import classify_email
from gmail_client import get_service, fetch_emails


emails = fetch_emails(get_service())

for email in emails:
    classification = classify_email(email)
    print(f"Email from {email['from']} classified as urgent: {classification['urgent']}. Reason: {classification['reason']}")
