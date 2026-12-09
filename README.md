# Blind Box Studio

A static virtual blind box simulator with animated random character reveals. Images and series configuration live in this repository. Pull history is session-only.

## GitHub Pages

In Settings → Pages, select GitHub Actions as the source. Merge the deployment workflow into main, or run it manually from Actions. The workflow validates the collection assets and publishes only the site files. No build dependencies, database or secrets are needed.

## Add a collection

Upload the box and character pictures to the repository and add a series to collections.json with relative image paths. Each character has equal odds; duplicates are possible.

## Local development

Run `python3 -m http.server 8000` and open http://localhost:8000.
