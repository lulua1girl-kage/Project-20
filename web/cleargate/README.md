# ClearGate — Project-20 web companion

ClearGate is a static digital-access security workspace stored separately from the 20 native Android applications in this repository.

## Current features
- Local inventory of accounts and shared links, with search and review status.
- Security hygiene checklist.
- Optional Google OAuth authorization using the narrower `drive.file` scope.
- Google Picker lets the user choose up to 25 Drive files for a read-only sharing-permission check.
- Direct link to Google's official third-party connections management page.
- Responsive professional-blue interface.
- A draft privacy notice at `privacy.html` describing the current client-side data flow.

## What ClearGate checks — and what it does not
- The user chooses the files. ClearGate does not enumerate or scan the user's entire Drive.
- The audit reads file metadata and permission entries for the selected files; it does not download file contents.
- It reports broad anyone/domain permissions and the presence of named user/group permission entries.
- “No broad access detected” is not a guarantee that a file is private. Named-person access may exist, and inherited, shared-drive, or externally managed permission cases may not be fully represented.
- ClearGate does not change or revoke permissions. Users must review and make changes at Google Drive.
- Google manages third-party app connections. ClearGate links to Google's official connection-management page and does not claim API-based enumeration or revocation.
- Account and shared-link inventory records are stored in browser localStorage on that device/browser. They are not synced to a server.
- Google access tokens are held in memory only for the current browser session. No passwords, MFA codes, recovery codes, or client secrets are collected.

## Google Cloud setup
1. Create or select a Google Cloud project.
2. Enable **Google Drive API** and **Google Picker API**.
3. Configure Google Auth Platform / OAuth consent screen. Add your own account as a test user while the app is in testing.
4. Create an OAuth client ID of type **Web application**. Add the deployed site origin under Authorized JavaScript origins. For this GitHub Pages project, the origin is `https://lulua1girl-kage.github.io` (origin only; do not add the `/Project-20/` path).
5. In the OAuth data-access configuration, request `openid`, `email`, `profile`, and `https://www.googleapis.com/auth/drive.file`. This is the selected-file approach; do not restore the broader `drive.metadata.readonly` scope without a deliberate security and verification review.
6. Create a browser API key for Google Picker. Restrict it to the deployed HTTP referrer (and your local development origin if needed) and restrict its API usage to Google Picker API where supported.
7. Copy `config.example.js` to `config.js` and fill in:
   - `GOOGLE_CLIENT_ID`: OAuth web client ID.
   - `GOOGLE_API_KEY`: restricted browser API key for Picker.
   - `GOOGLE_APP_ID`: numeric Google Cloud project number (not the project name or OAuth client ID).
8. Never put an OAuth client secret in browser code or commit one to GitHub. The client ID and restricted browser API key are public configuration values, not secrets.

The Google Picker integration cannot work until all three values are configured and the deployed origin is authorized. Review and complete `privacy.html` before public release; it is a project draft, not a legal compliance certification. Without them, the local inventory and checklist remain usable, but Google file selection is unavailable.

## GitHub Pages deployment
The workflow `.github/workflows/deploy-cleargate.yml` deploys this folder when ClearGate files change on `main`. In repository Settings → Pages, select **GitHub Actions** as the build and deployment source.

Expected project URL: `https://lulua1girl-kage.github.io/Project-20/`

## Local preview
Serve this directory from a local HTTP server rather than opening the HTML file directly. Add that local origin to the OAuth client's Authorized JavaScript origins and the Picker API key's HTTP-referrer restrictions. Without Google configuration, the local inventory and checklist still work.
