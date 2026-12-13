from dotenv import load_dotenv
from groq import Groq
import json

load_dotenv()

client = Groq()


def classify_email(email):
    user_text = f"From: {email['from']}\nSubject: {email['subject']}\n\n{email['body']}"
    response = client.chat.completions.create(
    model="openai/gpt-oss-120b",
    messages=[{
        "role": "system",
        "content": 'Decide if this email is urgent. Reply ONLY with JSON like {"urgent": true, "reason": "one short sentence"}'

    }, {
        "role": "user",
        "content": user_text
    }],

    response_format = {"type": "json_object"}
    )

    return json.loads(response.choices[0].message.content)

with open("sample_emails.py") as f:
    emails = json.load(f)

for email in emails:
    classification = classify_email(email)
    print(f"Email from {email['from']} classified as urgent: {classification['urgent']}. Reason: {classification['reason']}")




