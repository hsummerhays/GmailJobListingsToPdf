import os
import sys
import pickle
import base64
from googleapiclient.discovery import build
from google_auth_oauthlib.flow import InstalledAppFlow
from google.auth.transport.requests import Request
from bs4 import BeautifulSoup

# We use ReportLab to generate a clean PDF from the email plain text to avoid external C-library dependency issues.
from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_CENTER

# Define paths and scope
SCOPES = ['https://mail.google.com/']
TOKEN_PATH = 'token.pickle'

# Dynamically locate the client secret file if it exists to avoid hardcoding specific user client IDs
import glob
secret_files = glob.glob('client_secret_*.json')
CREDENTIALS_PATH = secret_files[0] if secret_files else 'client_secret.json'

OUTPUT_DIR = r"D:\Current\Personal\New Job 2026\Resume 2026v7\Job Postings"

def authenticate_gmail():
    creds = None
    if os.path.exists(TOKEN_PATH):
        with open(TOKEN_PATH, 'rb') as token:
            creds = pickle.load(token)
    
    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            if not os.path.exists(CREDENTIALS_PATH):
                print(f"Error: Please place your OAuth 2.0 client secrets file '{CREDENTIALS_PATH}' in the script directory.")
                sys.exit(1)
            flow = InstalledAppFlow.from_client_secrets_file(CREDENTIALS_PATH, SCOPES)
            creds = flow.run_local_server(port=0)
        
        with open(TOKEN_PATH, 'wb') as token:
            pickle.dump(creds, token)
            
    return build('gmail', 'v1', credentials=creds)

def clean_filename(name):
    cleaned = "".join(c for c in name if c.isalnum() or c in (' ', '-', '_')).strip()
    return cleaned[:100]

def create_pdf_from_text(filepath, subject, date_str, html_content):
    # Strip HTML tags nicely using BeautifulSoup to extract pure text structure
    soup = BeautifulSoup(html_content, 'lxml')
    text_content = soup.get_text('\n', strip=True)
    
    doc = SimpleDocTemplate(filepath, pagesize=letter, rightMargin=54, leftMargin=54, topMargin=54, bottomMargin=54)
    story = []
    
    styles = getSampleStyleSheet()
    
    # Custom Styles
    title_style = ParagraphStyle(
        'EmailTitle',
        parent=styles['Heading1'],
        fontSize=20,
        leading=24,
        textColor='#1a0dab',
        spaceAfter=10
    )
    
    meta_style = ParagraphStyle(
        'EmailMeta',
        parent=styles['Normal'],
        fontSize=10,
        leading=14,
        textColor='#666666',
        spaceAfter=20
    )
    
    body_style = ParagraphStyle(
        'EmailBody',
        parent=styles['Normal'],
        fontSize=11,
        leading=16,
        textColor='#333333'
    )
    
    # Subject & Date
    story.append(Paragraph(subject, title_style))
    story.append(Paragraph(f"<b>Date:</b> {date_str}", meta_style))
    story.append(Spacer(1, 10))
    
    # Format lines into Paragraph flowables to wrap nicely on the page
    for line in text_content.split('\n'):
        line = line.strip()
        if line:
            # Escape HTML characters for XML ReportLab parser
            line = line.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')
            story.append(Paragraph(line, body_style))
            story.append(Spacer(1, 6))
            
    doc.build(story)

def process_emails():
    service = authenticate_gmail()
    
    query = 'label:INBOX ("job" OR "hiring" OR "position" OR "career" OR "opportunity" OR "role" OR "listing" OR "posting")'
    print(f"Searching Gmail with query: {query}")
    
    results = service.users().messages().list(userId='me', q=query).execute()
    messages = results.get('messages', [])
    
    if not messages:
        print("No matching job listing emails found in inbox.")
        return
        
    print(f"Found {len(messages)} matching messages. Processing...")
    
    if not os.path.exists(OUTPUT_DIR):
        os.makedirs(OUTPUT_DIR, exist_ok=True)
        print(f"Created output directory: {OUTPUT_DIR}")
        
    for msg_meta in messages:
        msg_id = msg_meta['id']
        message = service.users().messages().get(userId='me', id=msg_id, format='full').execute()
        
        headers = message['payload']['headers']
        subject = "No Subject"
        date_str = ""
        for header in headers:
            if header['name'].lower() == 'subject':
                subject = header['value']
            elif header['name'].lower() == 'date':
                date_str = header['value']
                
        print(f"\nProcessing message ID {msg_id}: {subject}")
        
        # Extract HTML/plain content from payload
        html_body = ""
        parts = [message['payload']]
        while parts:
            part = parts.pop()
            mime_type = part.get('mimeType')
            body = part.get('body', {})
            data = body.get('data')
            
            if mime_type == 'text/html' and data:
                html_body = base64.urlsafe_b64decode(data).decode('utf-8', errors='ignore')
                break
            elif mime_type == 'text/plain' and data and not html_body:
                html_body = f"<pre>{base64.urlsafe_b64decode(data).decode('utf-8', errors='ignore')}</pre>"
            
            if 'parts' in part:
                parts.extend(part['parts'])
                
        if not html_body:
            print("Could not find message body. Skipping.")
            continue
            
        filename = f"{clean_filename(subject)}_{msg_id}.pdf"
        filepath = os.path.join(OUTPUT_DIR, filename)
        
        try:
            print(f"Generating PDF: {filename}")
            create_pdf_from_text(filepath, subject, date_str, html_body)
            
            print(f"Moving message {msg_id} to Trash...")
            service.users().messages().trash(userId='me', id=msg_id).execute()
            print("Successfully moved to Trash.")
            
        except Exception as e:
            print(f"Error processing email {msg_id}: {e}")

if __name__ == "__main__":
    process_emails()
