# Gmail Job Listings to PDF & Highlights Generator

This workspace contains utility scripts designed to automate the archiving of job-related emails from Gmail into beautifully formatted PDFs and generate professional profile highlight documents.

---

## Workspace Structure

*   **[`gmail_to_pdf.py`](./gmail_to_pdf.py)**: Searches a user's Gmail inbox for job listings and hiring emails, extracts their content, converts them to formatted PDF files, saves them to a local directory, and moves the processed emails to the Gmail Trash.
*   **[`generate_highlights_pdf.py`](./generate_highlights_pdf.py)**: Generates a stylized, one-page PDF highlighting Hugh Summerhays' extensive systems engineering and solutions architecture project history.
*   **`client_secret_*.json`**: The Google Cloud OAuth 2.0 client secret file used to authorize Gmail API access.

---

## Prerequisites

Ensure you have Python 3.7+ installed. Install the required external libraries using `pip`:

```bash
pip install google-api-python-client google-auth-oauthlib google-auth-httplib2 beautifulsoup4 reportlab lxml
```

---

## 1. Gmail Job Listings Archiver ([`gmail_to_pdf.py`](./gmail_to_pdf.py))

This script connects to your Gmail account using the secure Google Mail API, searches your inbox for messages matching job listings, parses their HTML or plain-text body, and exports them to individual PDFs.

### Features
*   **Targeted Search**: Automatically queries the inbox with: `label:INBOX ("job" OR "hiring" OR "position" OR "career" OR "opportunity" OR "role" OR "listing" OR "posting")`.
*   **Beautiful PDF Rendering**: Parses email content using BeautifulSoup and structures it into wrapping, readable paragraphs via ReportLab.
*   **Inbox Management**: Moves successfully processed emails to the Trash to prevent duplicate processing on subsequent runs.
*   **OAuth 2.0 Authentication**: Securely authenticates with Google APIs and caches session tokens locally.

### Setup & Authentication
1.  Go to the [Google Cloud Console](https://console.cloud.google.com/).
2.  Create a project and enable the **Gmail API**.
3.  Configure your **OAuth consent screen** (Internal or External with your email as a test user) and add the `https://mail.google.com/` scope.
4.  Create an **OAuth client ID** (Application type: *Desktop application*).
5.  Download the client secret JSON file and save it in this project directory.
6.  Ensure the filename matches the format expected by [`gmail_to_pdf.py`](./gmail_to_pdf.py) (the script will automatically locate files matching `client_secret_*.json`).

### Configuration
You can customize the script behavior by editing these variables in [`gmail_to_pdf.py`](./gmail_to_pdf.py):
*   `OUTPUT_DIR`: The destination directory where job listing PDFs are saved (default: `D:\Current\Personal\New Job 2026\Resume 2026v7\Job Postings`).
*   `query`: The Gmail search query to filter specific emails.

### Execution
Run the script from the command line:

```bash
python gmail_to_pdf.py
```
*Note: On the first run, a browser window will open asking you to authenticate and grant permission to read/write your Gmail account. A `token.pickle` file will be created to store credentials for future runs.*

---

## 2. Professional Highlights Generator ([`generate_highlights_pdf.py`](./generate_highlights_pdf.py))

This script programmatically designs and exports a modern, single-page professional highlights document containing key architectural project case studies.

### Features
*   **Custom Page Budgeting**: Employs tight margins and custom vertical Spacers to guarantee a clean, professional, single-page layout.
*   **Modern Palette**: Uses a slate-and-blue theme designed to stand out digitally or in print.
*   **Clean Typography**: Integrates structured styling for headings, contact details, technology badges, and case study descriptions.

### Execution
Run the script to generate the highlights PDF:

```bash
python generate_highlights_pdf.py
```
This produces `Hugh_Summerhays_Highlights.pdf` in your current working directory.

