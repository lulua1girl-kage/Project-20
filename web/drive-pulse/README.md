# Drive Pulse — Project-20 working copy

This directory contains an MIT-licensed working copy of [Drive Pulse](https://github.com/adamwdb/drive-pulse), maintained separately from ClearGate. The upstream MIT license and attribution are retained in [LICENSE](LICENSE).

## Current capabilities

- Local Google Drive metadata inventory and storage summaries.
- Risk classification for public, domain, named-user, external, and stale sharing.
- Per-file permission inspection, including principal type, role, email/domain, link-discovery setting, and expiration where Google returns them.
- Searchable audit explorer with keyboard focus indicators and a mobile-friendly scroll layout.
- Local SQLite metadata storage.

## Permission management boundary

The current Google OAuth scope is `drive.metadata.readonly`. Drive Pulse can **inspect** permission metadata but cannot add, change, or revoke permissions. The permission details panel links to the file in Google Drive, where an authorised owner can manage access manually.

Do not describe an empty or incomplete permission list as proof that a file is private. Google may omit information because of API limitations, inherited permissions, shared-drive context, or the signed-in user's access level. Always verify consequential changes in Google Drive itself.

## Local setup

Requirements: Python 3.11+, `uv`, and a Google Cloud project with the Google Drive API enabled.

1. Create a Google OAuth client of type **Desktop app**.
2. Download the OAuth client file and place it in this directory as `credentials.json`.
3. From this directory, install and run:

```bash
uv sync
uv run uvicorn src.main:app --host 127.0.0.1 --port 8000
```

4. Open [http://127.0.0.1:8000](http://127.0.0.1:8000).
5. Run the app's Sync action to authenticate and populate the local metadata database.

Keep `credentials.json`, `token.json`, and `drive_health.db` private. They are local runtime data and must never be committed.

## Security posture

- The documented server command binds to loopback (`127.0.0.1`) only. Do not expose this app to a LAN, public host, reverse proxy, or the internet: its local API does not yet implement user authentication or a multi-user authorization model.
- Google access is read-only. No Drive file contents are downloaded by the metadata sync.
- The API returns a generic sync failure message; diagnostic details remain in the local server log.
- This is a development tool, not a security certification or a substitute for Google's own access controls.

## Accessibility work completed

- Audit Explorer now supports vertical page scrolling on small screens instead of locking the viewport.
- The file table can scroll horizontally on narrow screens.
- Interactive controls have visible keyboard-focus outlines.
- Permission inspection uses a labelled dialog with a close control and readable permission descriptions.

## Next work

1. Add explicit permission-level explanations and stale-data indicators.
2. Design a permission-change workflow only after reviewing OAuth scope, ownership checks, confirmation UX, audit logging, and rollback limitations.
3. Add automated tests for permission classification and database migration.
4. Perform a full accessibility review (keyboard navigation, screen-reader labels, contrast, zoom/reflow).

## License

MIT. See [LICENSE](LICENSE) and the upstream repository for original authorship and history.
