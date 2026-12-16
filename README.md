<!-- markdownlint-disable MD033 MD041 -->
<div align="center">

# Digital ID System

<h3>
  A Python CLI digital ID platform for issuing and verifying event credentials.
</h3>

<img alt="Static Badge" src="https://img.shields.io/badge/v0.4.0-alpha-red">

</div>
<!-- markdownlint-enable MD033 MD041 -->

> [!WARNING]
> This is a working prototype, changes in development will occur rapidly and may not reflect the final system.

## Ethical Disclaimer

> This project is approximately 50% AI-assisted using GitHub Copilot. The developer directed the design, reviewed the output, tested the system, and made the final changes.

## Features

* Able to read ID entries from Google Form via Google Sheets integration through OAuth
* Lookup ID entries and generate a QR with given information
* Local server (Flask) and offline-capable for QR verification
* Python cryptography signature via Ed25519

## How it works

### ID Lookup and QR generation

1. Asks for event name and expiry date (to be improved soon!).
2. Connects to Google Sheets and loads the ID records. The first time, it asks you to sign in. (OAuth)
3. User enters an ID number from the form.
4. Program checks the Google sheets form.
5. ID status is checked:

   | Status | Result |
   | --- | --- |
   | `approved` | ID is approved and details are shown |
   | `pending` | ID is currently pending and details are shown |
   | `revoked` or `denied` | Access is denied |
   | Any other status | Access is denied |

6. If `approved`, asks whether to generate a QR code. If yes, the QR code is saved in `generated_qr_images`.

7. If the ID number is not found in Google Sheets, the user is notified and asked to try again.

### QR verification

#### Online (Flask server)

1. The Flask server starts with `backend/verify_app.py` and hosts the verifier page.
2. The page can be opened at `https://127.0.0.1:5000` on the computer running the server.
3. A phone on the same network can open `https://<computer-local-ip>:5000` to use the verifier.
4. The page uses the device camera to scan the QR code.
5. The verifier checks the QR code's signature, expiry date, and ID status.
6. The page shows whether the ID is valid and approved.

#### Offline (Python file)

1. The verifier reads a saved QR image from the local computer.
2. It decodes the QR code and checks its digital signature.
3. It checks whether the QR code has expired.
4. It checks whether the ID status is approved.
5. The terminal shows whether the QR code is valid and approved.

## Dependencies

**_Refer to requirements.txt_**

Install the dependencies:

```bash
python -m pip install -r requirements.txt
```

## Initial Setup

### Google Sheets (via Google Cloud/OAuth)

> [!IMPORTANT]
> Make sure you have a Google Cloud account available, this will not incur any credits or payments for using the OAuth session.

1. In Google Cloud, create a project and enable the **Google Sheets API**.
2. Configure the OAuth consent screen under **APIs & Services > OAuth consent
   screen**. Choose **External**, add your Google account as a test user, and
   request the read-only Google Sheets scope.
3. Under **APIs & Services > Credentials**, create an OAuth client ID for a
   **Desktop app**. Download its JSON file and save it in the project root as
   `oauth_client.json`. This file is ignored by Git; do not commit or share it.
4. Make sure the Google account used for OAuth has at least **Viewer** access to
   the spreadsheet.
5. Copy the spreadsheet ID from its URL:
   `https://docs.google.com/spreadsheets/d/SPREADSHEET_ID/edit`.
6. Install the Python dependencies as described above.
7. Copy `sheets_config.example.json` to `sheets_config.json`.

   * Linux/macOS:

     ```bash
     cp sheets_config.example.json sheets_config.json
     ```

   * Windows (PowerShell):

     ```powershell
     Copy-Item sheets_config.example.json sheets_config.json
     ```

   Replace the placeholder in `sheets_config.json` with the spreadsheet ID:

   ```json
   {
     "spreadsheet_id": "your-spreadsheet-id"
   }
   ```

   `sheets_config.json` is ignored by Git; do not commit it.

8. If the worksheet is not named `Form Responses 1`, set
   `GOOGLE_WORKSHEET_NAME` to its name before starting the app.

   Linux/macOS:

   ```bash
   export GOOGLE_WORKSHEET_NAME="Responses"
   ```

   Windows (PowerShell):

   ```powershell
   $env:GOOGLE_WORKSHEET_NAME = "Responses"
   ```

9. From the project root, start the CLI:

   ```bash
   python main.py
   ```

On the first run, the app opens a browser for Google sign-in and consent. It
saves the authorization token in `token.json` for later runs; this file is
ignored by Git and should not be shared.

The worksheet must contain headers matching these fields: `ID`, `Last Name`,
`First Name`, `Role`, `Sub-role`, `Headshot`, `Band Name`, `Status`, `Timestamp`,
and `Email Address`. Header matching ignores capitalization and extra spaces,
and accepts common aliases. Each row after the header represents one ID record.

The CLI can also start the local phone verifier. For details on using it, see
[QR verification](#qr-verification).
