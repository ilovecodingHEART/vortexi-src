# Previewing the theme

You do **not** need PostgreSQL, Redis, S3, FFmpeg, RCCService or a config file
to look at the frontend. `tools/preview.py` renders the real templates against
mock data, so you can see and edit the theme on any machine — including a
locked-down Chromebook via GitHub Codespaces.

---

## Option A — GitHub Codespaces (works on a school Chromebook)

1. Go to the repo on GitHub.
2. Switch to the branch with the retheme.
3. **Code ▸ Codespaces ▸ Create codespace on this branch.**
4. Wait for it to build. The preview server starts on its own.
5. A toast appears offering to open port **5000** — click **Open in Browser**.
   (If you miss it, use the **PORTS** tab at the bottom and click the globe
   icon next to port 5000.)

> **Heads up:** this repo is ~1.3 GB because of the committed game clients and
> RCCService binaries, so the first build takes a few minutes. If that is
> painful, see *Option C*.

If the server is not already running, start it manually in the terminal:

```bash
pip install flask
python vortexiwebsite/tools/preview.py
```

## Option B — Locally

```bash
cd vortexiwebsite
pip install flask
python tools/preview.py
```

Open <http://localhost:5000>.

## Option C — Shallow clone (much faster)

The full history is ~345 MB. To grab only what you need:

```bash
git clone --depth 1 --branch <branch> --filter=blob:none \
  https://github.com/<owner>/vortexi-src.git
cd vortexi-src/vortexiwebsite
pip install flask
python tools/preview.py
```

---

## What you get

The index page lists every previewable page and shows a swatch strip of the
core theme tokens:

- **Home / dashboard** — plus "all alerts" and "empty state" variants
- **Login, Signup, Password reset, 2FA** — the shared auth chrome
- **Games list** — game cards, vote bars, pagination
- **403 / 404 / 405 / 500** — plus a "500 debug mode" variant that shows the
  traceback panel (normally hidden unless `DEBUG` is on)
- **Terms, Privacy, About, Downloads, Drivers** — long-form pages

Avatars and game icons are generated SVG placeholders, so nothing appears as a
broken image.

---

## Editing the theme

Templates and CSS are re-read on every request. **Edit, save, refresh.**

**Recolour everything** — `app/static/css/theme.css`, the `:root` block at the
top. Try changing `--vx-accent` and `--vx-accent-2` first; they drive the
gradient used on the wordmark, buttons, sidebar rail and vote bars.

**Or without touching CSS** — set `THEME_OVERRIDES` in `config.py`:

```python
THEME_OVERRIDES = {
    "--vx-accent":   "#ff6b35",
    "--vx-accent-2": "#ffb020",
    "--vx-bg":       "#0a0a0a",
}
```

The preview reads `config.py` when it can import it. If your config imports
`redis`/`apscheduler` and those are not installed, it quietly falls back to
built-in defaults and says so on startup — the theme still previews fine.

**Rebrand** — `SITE_NAME`, `SITE_TAGLINE`, `DISCORD_INVITE_URL`, `SITE_LOGO_URL`
and friends in `config.py`. Setting `DISCORD_INVITE_URL = ""` removes every
Discord link in the UI.

---

## Notes

- This is a standalone Flask app. It never imports the real app factory, opens
  a database connection, or writes anything. It cannot affect a live install.
- It binds `0.0.0.0` so Codespaces can forward the port. That is fine for a
  dev container; do not expose it on a public server.
- Unknown template variables render as empty rather than erroring, so pages
  that need context this tool does not mock still display their layout.
- After changing CSS on a real deployment, bump `BUILD_HASH` in
  `app/build_version.py` — it is the cache-buster on every stylesheet URL.
