# Milestones and To-Do List

## [DONE/MERGED] Milestone 1: Google Sheets digital ID integration

- [x] Connected the app to Google Sheets.
- [x] Added Google OAuth login and token reuse.
- [x] Read Google Form responses.
- [x] Matched columns by header name.
- [x] Added ID, name, role, band, and status fields.
- [x] Added approved, pending, revoked, invalid, and unknown ID handling.
- [x] Displayed ID details in the CLI.
- [x] Added setup instructions to the README.
- [x] Added required dependencies.

## [DONE] Milestone 2: QR code generation

- [x] Added ID, event, and expiry to QR data.
- [x] Signed QR data to prevent unnoticed changes.
- [x] Generate QR images for approved IDs.
- [x] Added a prompt to generate and preview QR codes.
- [x] Created a folder for generated QR codes.

## [DONE] Milestone 3: Test and harden ID verification

- [x] Tested approved, pending, revoked, and unknown IDs.
- [x] Tested duplicate IDs.
- [x] Improved error messages.
- [x] Tested missing Google Sheet columns.
- [x] Confirmed private files are ignored by Git.

## [MERGED PR #3] Milestone 4: QR scanning and verification

- [x] Read QR data from images.
- [x] Verified QR signatures.
- [x] Checked expiry dates and approval status.
- [x] Displayed clear results.
- [x] Tested valid, changed, expired, and revoked QR codes.

## [MERGED] Milestone 5: Event-ready bouncer verification

**This milestone is now able to use for the event on Nov 20, if Milestone 6 not finished.**

Goal: a reliable prototype for event use. A laptop runs the local Flask
verifier, and a phone or tablet scans QR codes through its browser.

- [x] Run the verifier on a laptop.
- [x] Start the local Flask web app.
- [x] Add a browser scan page.
- [x] Scan QR codes with a device camera.
- [x] Connect scans to signature verification.
- [x] Display clear results.
- [x] Support repeated scanning.
- [x] Handle invalid and unreadable QR codes.
- [x] Work without internet access.
- [x] Test the event workflow.
- [x] Prepare a laptop backup method.

## [ONGOING] Milestone 6 [Refer to GitHub issues]: Cleanups

Track this milestone on the [Kanban board](https://github.com/users/nutuxedo/projects/6/views/1?system_template=kanban).

Planned before or after the November 20 event:
Also check [FEEDBACK_TESTS.md](./FEEDBACK_TESTS.md) for additional information.

- [x] Add one CLI menu for ID lookup/QR generation and QR-image verification. ([#10](https://github.com/nutuxedo/DigitalIDSystem/issues/10))
- [x] Integrate the Flask phone verifier into the CLI menu. ([#15](https://github.com/nutuxedo/DigitalIDSystem/issues/15))
- [x] Show ID details in the verifier app. [MUST] ([#9](https://github.com/nutuxedo/DigitalIDSystem/issues/9))
- [x] Protect the private signing key. ([#5](https://github.com/nutuxedo/DigitalIDSystem/issues/5))
- [x] Check current revocation status. ([#7](https://github.com/nutuxedo/DigitalIDSystem/issues/7))
- [x] Handle malformed QR data safely. ([#6](https://github.com/nutuxedo/DigitalIDSystem/issues/6))
- [x] Detect public/private key mismatches. ([#8](https://github.com/nutuxedo/DigitalIDSystem/issues/8))
- [ ] Redo the README. ([#13](https://github.com/nutuxedo/DigitalIDSystem/issues/13))
- [x] Cleanup the COLUMN_ALIASES at sheets.py. ([#18](https://github.com/nutuxedo/DigitalIDSystem/issues/18))
- [x] Address public testing feedback from [FEEDBACK_TESTS.md](./FEEDBACK_TESTS.md). ([#19](https://github.com/nutuxedo/DigitalIDSystem/issues/19))

## Milestone 7: Post-gig update

Track this milestone on the [Kanban board](https://github.com/users/nutuxedo/projects/6/views/1?system_template=kanban).

- [ ] Build a native Android QR verifier. ([#12](https://github.com/nutuxedo/DigitalIDSystem/issues/12))
- [ ] Simplify the directory (looks too messy). ([#21](https://github.com/nutuxedo/DigitalIDSystem/issues/21))
- [ ] Package the project into an executable. ([#22](https://github.com/nutuxedo/DigitalIDSystem/issues/22))
- [ ] Audience integration (like an event ticket). ([#23](https://github.com/nutuxedo/DigitalIDSystem/issues/23))
- [ ] Store less personal information in QR codes. (Opaque QRs) ([#11](https://github.com/nutuxedo/DigitalIDSystem/issues/11))
- [ ] **Very low priority:** Choose a final software name from [SOFTWARE_NAME_IDEAS.md](./SOFTWARE_NAME_IDEAS.md). ([#20](https://github.com/nutuxedo/DigitalIDSystem/issues/20))
- [ ] Start implementing automated tests with `pytest` [#17](https://github.com/nutuxedo/DigitalIDSystem/issues/17)
- [ ] Make Google Sheets spreadsheet ID not an environment variable. [#26](https://github.com/nutuxedo/DigitalIDSystem/issues/26)
