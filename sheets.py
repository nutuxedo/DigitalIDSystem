# Google Sheets lookup functionality

import json
import os
from pathlib import Path

DEFAULT_OAUTH_CLIENT_FILE = "oauth_client.json"
DEFAULT_OAUTH_TOKEN_FILE = "token.json"
DEFAULT_SHEETS_CONFIG_FILE = "sheets_config.json"
SHEETS_CONFIG_EXAMPLE_FILE = "sheets_config.example.json"
DEFAULT_WORKSHEET_NAME = "Form Responses 1"
SCOPES = ["https://www.googleapis.com/auth/spreadsheets.readonly"]

# Each key is the field name used by the program.
# Its aliases are accepted as Google Sheets column headers.
COLUMN_ALIASES = {
    "id": {
        "id",
        "id number",
        "id_number",
        "idnumber",
    },
    "lastname": {
        "last name",
        "lastname",
        "surname",
    },
    "firstname": {
        "first name",
        "firstname",
        "given name",
    },
    "role": {
        "role",
        "roles",
        "position",
    },
    "subrole": {
        "sub-role",
        "subrole",
    },
    "headshot": {
        "headshot picture",
        "headshot",
        "please upload your face (headshot)",
    },
    "bandname": {
        "band",
        "band name",
        "bandname",
        "name of band/artist",
    },
    "status": {
        "status",
        "approval status",
        "id status",
    },
    "timestamp": {
        "timestamp",
        "time",
        "date and time",
    },
    "email": {
        "email address",
        "email",
        "email add",
    },
}


def _normalize_column_name(column_name):
    # Make headers easier to compare by ignoring case, spacing, and underscores.
    return " ".join(str(column_name).strip().lower().replace("_", " ").split())


def _find_columns(headers):
    # Match each required field to the header used in the worksheet.
    normalized_headers = {
        _normalize_column_name(header): header for header in headers
    }
    columns = {}

    for field, aliases in COLUMN_ALIASES.items():
        matching_header = next(
            (
                normalized_headers[normalized_header]
                for normalized_header in normalized_headers
                if normalized_header in aliases
            ),
            None,
        )
        if matching_header is None:
            raise RuntimeError(
                f"Google Sheet is missing a column for '{field}'. "
                f"Expected one of: {', '.join(sorted(aliases))}."
            )
        columns[field] = matching_header

    return columns


def _load_spreadsheet_id(config_file=DEFAULT_SHEETS_CONFIG_FILE):
    config_path = Path(config_file)
    try:
        config = json.loads(config_path.read_text(encoding="utf-8"))
    except FileNotFoundError as error:
        raise RuntimeError(
            f"Google Sheets config file not found at '{config_path}'. Copy "
            f"'{SHEETS_CONFIG_EXAMPLE_FILE}' to '{DEFAULT_SHEETS_CONFIG_FILE}' "
            "and set 'spreadsheet_id'."
        ) from error
    except json.JSONDecodeError as error:
        raise RuntimeError(
            f"Google Sheets config file '{config_path}' must contain valid JSON."
        ) from error
    except OSError as error:
        raise RuntimeError(
            f"Could not read Google Sheets config file '{config_path}'."
        ) from error

    if not isinstance(config, dict):
        raise RuntimeError(
            f"Google Sheets config file '{config_path}' must contain a JSON object."
        )

    spreadsheet_id = config.get("spreadsheet_id")
    if not isinstance(spreadsheet_id, str) or not spreadsheet_id.strip():
        raise RuntimeError(
            f"Google Sheets config file '{config_path}' must set a non-empty "
            "'spreadsheet_id'."
        )

    return spreadsheet_id.strip()


def load_id_lists():
    """Read ID records from the Google Form response worksheet."""
    # Keep OAuth files and worksheet selection configurable for deployments.
    oauth_client_file = Path(
        os.getenv("GOOGLE_OAUTH_CLIENT_FILE", DEFAULT_OAUTH_CLIENT_FILE)
    )
    oauth_token_file = Path(
        os.getenv("GOOGLE_OAUTH_TOKEN_FILE", DEFAULT_OAUTH_TOKEN_FILE)
    )
    worksheet_name = os.getenv("GOOGLE_WORKSHEET_NAME", DEFAULT_WORKSHEET_NAME)

    if not oauth_client_file.is_file():
        raise RuntimeError(
            f"OAuth client file not found at '{oauth_client_file}'. "
            "Download a Desktop OAuth client JSON file and save it as "
            f"'{DEFAULT_OAUTH_CLIENT_FILE}', or set GOOGLE_OAUTH_CLIENT_FILE."
        )
    spreadsheet_id = _load_spreadsheet_id()

    # Import Google libraries only when this feature is used.
    try:
        import gspread
        from google.auth.exceptions import RefreshError
        from google.auth.transport.requests import Request
        from google.oauth2.credentials import Credentials
        from google_auth_oauthlib.flow import InstalledAppFlow
    except ImportError as error:
        raise RuntimeError(
            "Google dependencies are missing. Install them with "
            "'python -m pip install -r requirements.txt'."
        ) from error

    credentials = None
    # Reuse the saved token when possible to avoid signing in every time.
    if oauth_token_file.is_file():
        credentials = Credentials.from_authorized_user_file(
            oauth_token_file,
            SCOPES,
        )

    if credentials is None or not credentials.valid:
        if credentials and credentials.expired and credentials.refresh_token:
            try:
                # Refresh an expired token before asking the user to sign in again.
                credentials.refresh(Request())
            except RefreshError:
                # The saved token can no longer be refreshed, so require a new login.
                print("token.json is expired or revoked. Please sign in again.")
                oauth_token_file.unlink(missing_ok=True)
                flow = InstalledAppFlow.from_client_secrets_file(
                    oauth_client_file,
                    SCOPES,
                )
                credentials = flow.run_local_server(port=0)
        else:
            # Start the browser-based OAuth flow when no usable token exists.
            flow = InstalledAppFlow.from_client_secrets_file(
                oauth_client_file,
                SCOPES,
            )
            credentials = flow.run_local_server(port=0)
        # Save the new or refreshed token for the next run.
        oauth_token_file.write_text(credentials.to_json(), encoding="utf-8")

    client = gspread.authorize(credentials)

    try:
        # Read all worksheet rows so IDs can be checked locally.
        worksheet = client.open_by_key(spreadsheet_id).worksheet(worksheet_name)
        rows = worksheet.get_all_records()
    except gspread.exceptions.GSpreadException as error:
        raise RuntimeError(
            "Could not read the worksheet. Check the spreadsheet ID, worksheet "
            "name, and that your Google account can access the sheet."
        ) from error

    if not rows:
        # An empty worksheet has no IDs to look up.
        return {}

    # Use the first row to map flexible headers to the program's field names.
    columns = _find_columns(rows[0].keys())
    id_lists = {}
    for row_number, row in enumerate(rows, start=2):
        id_number = str(row[columns["id"]]).strip()
        if not id_number:
            # Ignore blank rows or records without an ID.
            continue
        if id_number in id_lists:
            # Duplicate IDs would make the lookup result ambiguous.
            raise RuntimeError(
                f"Duplicate ID '{id_number}' found on worksheet row {row_number}."
            )

        # Store each record under its ID for fast lookup by the CLI.
        id_lists[id_number] = {
            field: str(row[header]).strip()
            for field, header in columns.items()
            if field != "id"
        }

    return id_lists
