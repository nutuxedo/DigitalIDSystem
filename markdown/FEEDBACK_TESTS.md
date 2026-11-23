# Public Testing Feedback

## November 8, 2026 - Test 1 [v0.2.0-alpha]

Did a public test with 2 people I know to see if the core functionality work
TLDR It did.

Areas needed for IMPROVEMENT:

- On verifier site, ID details should show on every QR scan (done)
- Event name and expiry date should be one-time set, with possible editing later on, really tedious trying to copypaste every run
- Consolidate the main.py as a menu screen for various functions (done)
- I know this may be complicated but QR should read the Google Sheets if still valid? very complicated but for now the bouncer would have a google sheet onhand aswell for double check (done)

Next test on November 20 (Music gig event) - Massive public testing (done)

## November 20, 2026 - Test 2 [v0.4.0-alpha]

- Ensure the verifier displays the Google Sheets ID and name, also possible add a link to the spreadsheet itself too.
- At the venue, the server worked with my friend's Android device connected with a mobile hotspot.
- QRs were able to scan and connect online through Google Sheets
- Google Sheets ID should be saved as a .json file, not an environmental variable. Took unnecessary time to solve the issue on why it does not work on a normal terminal window (not VS Code)
- There is a need now to include audience in it, making it an event pass or ticket.
- Should not need a laptop just to initiate a server, make it possible through a mobile phone (Android)
- Reinforces that this project must include Java/Kotlin in future developments.
- QR verifier start/stop in CLI menu not functioning correctly.
