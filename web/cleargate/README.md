# ClearGate — Project-20 web companion

ClearGate is a static web security workspace stored separately from the 20 native Android applications in this repository.

## Location
`web/cleargate/`

## Features
- Local inventory of accounts and shared links.
- Search, review status, and security checklist.
- Optional Google OAuth browser authorization.
- Read-only Google Drive metadata and permission audit (bounded to the first 50 recently modified files in this release).
- Direct link to Google's official third-party connections management page.
- Responsive professional-blue interface.

## Security boundaries
- No passwords, MFA codes, recovery codes, or secrets are collected.
- Inventory data is stored in browser localStorage.
- Google access token is held in memory only.
- The Drive scope is `drive.metadata.readonly`.
- The app does not download file contents, revoke OAuth grants, or modify file permissions.
- Google Account third-party app connections are managed by Google; ClearGate links to the official settings page and does not claim API-based enumeration or revocation.
- Drive permission results are limited by the Google API response and are not a guarantee of complete discovery, especially for inherited, shared-drive, or externally managed permissions.

## Google OAuth setup
1. Create a Google Cloud project and enable Google Drive API.
2. Configure the OAuth consent screen. Add test users while the app is in testing.
3. Create an OAuth client ID of type **Web application**.
4. Add the exact deployed GitHub Pages origin to Authorized JavaScript origins.
5. Copy `config.example.js` to `config.js` and set `GOOGLE_CLIENT_ID`.
6. Do not commit a client secret. A browser OAuth client ID is public configuration, not a secret.
7. Sensitive/restricted scope usage may require Google's verification and policy review before public release.

## GitHub Pages
The repository workflow `.github/workflows/deploy-cleargate.yml` deploys this folder when ClearGate files change on `main`. In repository Settings → Pages, select **GitHub Actions** as the build and deployment source. The expected project site URL is:

`https://lulua1girl-kage.github.io/Project-20/`

The Google OAuth authorized origin must match that exact origin.

## Local preview
Serve this directory from a local HTTP server (rather than opening the file directly) and configure an OAuth client authorized for that local origin. Without OAuth configuration, the inventory and checklist still work.
