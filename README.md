# Xenary song library

- `library/` — approved MIDI files served to every Xenary client.
- `manifest.json` — path/size/SHA-256 index consumed by the app.
- `pending/` — customer uploads. Files here are NEVER added to `library/` until reviewed.

To submit a song, place the `.mid`/`.midi`/`.kar` file in `pending/` and open a pull request.
