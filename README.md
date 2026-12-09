# Blind Box Studio

A mobile-friendly virtual blind box simulator. Create a series, upload packaging and character images, tap to shake and reveal a random character, and track duplicates and unlocked characters.

## Run locally

Serve the repository with `python3 -m http.server 8000` and open http://localhost:8000.

## Deploy

Cloudflare Pages: connect this repository, select main, choose no framework, leave the build command empty and use `.` as the output directory. No backend or environment variables are required for this MVP.

## Storage and odds

Series, image data and pull history are stored in IndexedDB on the current browser/device. Clearing site data deletes them. There is no account, cloud sync or sharing yet. Each character has equal independent odds and duplicates are possible. PNG, JPEG, WebP and GIF uploads up to 15 MB per image are supported, subject to browser storage limits.
