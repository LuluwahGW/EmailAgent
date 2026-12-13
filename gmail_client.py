from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
import os

SCOPES = ["https://www.googleapis.com/auth/gmail.readonly"]  # read-only permission

def get_service():
    creds = None
    if os.path.exists("token.json"):                     # logged in before? reuse the pass
        creds = Credentials.from_authorized_user_file("token.json", SCOPES)
    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())                      # pass expired, so renew it silently
        else:
            flow = InstalledAppFlow.from_client_secrets_file("credentials.json", SCOPES)
            creds = flow.run_local_server(port=0)         # opens the browser for login
        with open("token.json", "w") as f:
            f.write(creds.to_json())                      # save the pass for next time
    return build("gmail", "v1", credentials=creds)        # the Gmail client

def get_header(headers, name):
    for h in headers:
        if h["name"] == name:                 # does this header's name match the one we want?
            return h["value"]          # return its value
    return ""

def fetch_emails(service, max_results=5):
    resp = service.users().messages().list(
        userId="me", q="is:unread newer_than:2d", maxResults=max_results
    ).execute()

    emails = []
    for m in resp.get("messages", []):
        msg = service.users().messages().get(userId="me", id=m["id"]).execute()
        headers = msg["payload"]["headers"]
        emails.append({
            "from": get_header(headers, "From"),
            "subject": get_header(headers, "Subject"),
            "body": msg["snippet"],   # first ~200 characters of the email
        })
    return emails