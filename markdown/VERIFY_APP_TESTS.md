# `verify_app.py` Test Checklist

## Test run #1 — 2026-11-14

- Date: 2026-11-14
- Tester:
- Event:

## Results (test-run1)

- [x] Approved QR is accepted.
- [x] Revoked QR is rejected.
- [x] Denied QR is rejected.
- [x] Pending QR is shown in orange.
- [x] Changed ID details are rejected.
- [x] Unknown IDs are rejected.
- [ ] Tampered QR data is rejected.
- [ ] Expired QR is rejected.
- [x] Google Sheets connection status is shown.
- [x] Google Sheets timeout shows an error.
- [x] Camera stops after scanning.
- [x] ID details do not duplicate.
- [x] Mobile layout and QR frame work.

## Notes

- All completed checks passed.
- Tampered and expired QR tests were not run.

---

## Test run #2

- Date:
- Tester:
- Event:

## Results (test-run2)

- [x] Approved QR is accepted.
- [x] Revoked QR is rejected.
- [x] Denied QR is rejected.
- [x] Pending QR is shown in orange.
- [x] Changed ID details are rejected.
- [x] Unknown IDs are rejected.
- [x] Tampered QR data is rejected.
- [x] Expired QR is rejected.
- [x] Google Sheets connection status is shown.
- [x] Google Sheets timeout shows an error.
- [x] Camera stops after scanning.
- [x] ID details do not duplicate.
- [x] Mobile layout and QR frame work.

## Notes (test-run2)

- Ensure the verifier displays the Google Sheets ID and name, also possible add a link to the spreadsheet itself too.
- At the venue, the server worked with my friend's Android device connected with a mobile hotspot.
- QRs were able to scan and connect online through Google Sheets
- Google Sheets ID should be saved as a .json file, not an environmental variable. Took unnecessary time to solve the issue on why it does not work on a normal terminal window (not VS Code)
- There is a need now to include audience in it, making it an event pass or ticket.
- Should not need a laptop just to initiate a server, make it possible through a mobile phone (Android)
- Reinforces that this project must include Java/Kotlin in future developments.
- QR verifier start/stop in CLI menu not functioning correctly.
