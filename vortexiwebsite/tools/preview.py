#!/usr/bin/env python3
"""
Theme preview server — look at the frontend without a backend.

Renders the real Jinja templates against mock data, so you can see the
theme without PostgreSQL, Redis, S3, RCCService or any config.

    pip install flask
    python tools/preview.py

Then open http://localhost:5000 (in a Codespace, click the forwarded port
toast, or use the PORTS tab).

Nothing here touches the database or the app factory. It is a standalone
Flask app that only borrows the templates and static files, so it cannot
affect a production install.

Live-editing: templates and CSS are re-read on every request, so edit
theme.css, hit refresh, and the change is there.
"""

import os
import sys
from datetime import datetime, timedelta

try:
    from flask import Flask, render_template, Response, request, abort
    from jinja2 import ChainableUndefined
except ImportError:
    sys.exit(
        "Flask is not installed.\n\n"
        "  pip install flask\n\n"
        "That is the only dependency this preview needs."
    )

HERE = os.path.dirname(os.path.abspath(__file__))
WEBSITE = os.path.dirname(HERE)              # vortexiwebsite/
APP = os.path.join(WEBSITE, "app")
PAGES = os.path.join(APP, "pages")
STATIC = os.path.join(APP, "static")

if not os.path.isdir(PAGES):
    sys.exit(f"Could not find templates at {PAGES}\nRun this from the vortexiwebsite directory.")

app = Flask(
    __name__,
    template_folder=PAGES,
    static_folder=STATIC,
    static_url_path="/static",
)
app.config["SECRET_KEY"] = "preview-only"
app.config["DEBUG"] = False          # 500.html hides tracebacks unless this is True
app.jinja_env.undefined = ChainableUndefined   # unknown page vars render empty
app.jinja_env.auto_reload = True
app.config["TEMPLATES_AUTO_RELOAD"] = True


# ---------------------------------------------------------------------------
# Branding — mirrors the inject_branding() context processor in app/__init__.py.
# Edit these (or config.py) to see your own branding applied.
# ---------------------------------------------------------------------------

def load_branding():
    """Read branding from config.py if it imports cleanly, else use defaults.

    config.py pulls in redis/apscheduler, which may not be installed, so we
    fall back to sensible values rather than requiring the full stack.
    """
    defaults = dict(
        SITE_NAME="Vortexi",
        SITE_TAGLINE="relive childhood memories with freedom",
        SITE_DESCRIPTION="relive childhood memories with freedom",
        SITE_URL="https://www.vortexi.cc",
        BASE_DOMAIN="vortexi.cc",
        SITE_LOGO_URL="",
        SITE_FAVICON_URL="/static/img/vortex.ico",
        SITE_AUTH_IMAGE_URL="/static/img/LoginImage2.png",
        SITE_FOOTER_NOTE="Vortexi is not affiliated with Roblox Corporation.",
        SITE_YEAR=datetime.utcnow().year,
        DISCORD_INVITE_URL="https://discord.gg/example",
        SETUP_CDN_URL="https://setup.vortexi.cc/",
        THEME_OVERRIDE_CSS="",
    )
    try:
        sys.path.insert(0, WEBSITE)
        from config import Config  # noqa
        import re

        def build_overrides(ov):
            if not ov:
                return ""
            safe = []
            for k, v in ov.items():
                k, v = str(k).strip(), str(v).strip()
                if not re.fullmatch(r"--[A-Za-z0-9_-]+", k):
                    continue
                if re.search(r"[<>;{}\\]", v):
                    continue
                safe.append(f"{k}:{v}")
            return ":root{" + ";".join(safe) + "}" if safe else ""

        name = getattr(Config, "SITE_NAME", defaults["SITE_NAME"])
        note = getattr(Config, "SITE_FOOTER_NOTE", "")
        defaults.update(
            SITE_NAME=name,
            SITE_TAGLINE=getattr(Config, "SITE_TAGLINE", defaults["SITE_TAGLINE"]),
            SITE_DESCRIPTION=getattr(Config, "SITE_DESCRIPTION", defaults["SITE_DESCRIPTION"]),
            SITE_URL=getattr(Config, "BaseURL", defaults["SITE_URL"]),
            BASE_DOMAIN=getattr(Config, "BaseDomain", defaults["BASE_DOMAIN"]),
            SITE_LOGO_URL=getattr(Config, "SITE_LOGO_URL", ""),
            SITE_FAVICON_URL=getattr(Config, "SITE_FAVICON_URL", defaults["SITE_FAVICON_URL"]),
            SITE_AUTH_IMAGE_URL=getattr(Config, "SITE_AUTH_IMAGE_URL", defaults["SITE_AUTH_IMAGE_URL"]),
            SITE_FOOTER_NOTE=note.replace("{site}", name).replace("{year}", str(datetime.utcnow().year)),
            DISCORD_INVITE_URL=getattr(Config, "DISCORD_INVITE_URL", ""),
            SETUP_CDN_URL=getattr(Config, "SETUP_CDN_URL", defaults["SETUP_CDN_URL"]),
            THEME_OVERRIDE_CSS=build_overrides(getattr(Config, "THEME_OVERRIDES", {})),
        )
        print("  config.py loaded — using your branding")
    except Exception as e:
        print(f"  config.py not importable ({type(e).__name__}) — using preview defaults")
    return defaults


BRANDING = load_branding()


# ---------------------------------------------------------------------------
# Mock data
# ---------------------------------------------------------------------------

class Obj(dict):
    """dict that also supports attribute access, so it stands in for models."""
    __getattr__ = dict.get

    def __html__(self):
        return ""


NOW = datetime.utcnow()

USER = Obj(id=1, username="builderman", robux=1284000, tix=9450,
           unread_messages=3, inbound_trades=2, friend_requests=4,
           is_admin=True, pending_asset_count=7)

FRIENDS = [
    Obj(id=2, username="shedletsky", isonline=True, ingame=True),
    Obj(id=3, username="telamon", isonline=True, ingame=False),
    Obj(id=4, username="gusmanak", isonline=False, ingame=False),
    Obj(id=5, username="loleris", isonline=True, ingame=True),
    Obj(id=6, username="stickmasterluke", isonline=False, ingame=False),
    Obj(id=7, username="reesemcblox", isonline=True, ingame=False),
]

PLACES = [
    Obj(id=10, name="Crossroads", playercount=1240, playingcount=1240,
        likePercentage=92, placeyear=Obj(value="2016"), slug="crossroads"),
    Obj(id=11, name="Sword Fights on the Heights", playercount=860,
        playingcount=860, likePercentage=88, placeyear=Obj(value="2014"),
        slug="sword-fights"),
    Obj(id=12, name="Natural Disaster Survival", playercount=3120,
        playingcount=3120, likePercentage=95, placeyear=Obj(value="2016"),
        slug="natural-disaster"),
    Obj(id=13, name="Work at a Pizza Place", playercount=540,
        playingcount=540, likePercentage=79, placeyear=Obj(value="2016"),
        slug="pizza-place"),
    Obj(id=14, name="Base Wars", playercount=210, playingcount=210,
        likePercentage=64, placeyear=Obj(value="2014"), slug="base-wars"),
    Obj(id=15, name="Murder Mystery", playercount=1890, playingcount=1890,
        likePercentage=86, placeyear=Obj(value="2016"), slug="murder-mystery"),
]


def paginate(items):
    return Obj(items=items, page=1, pages=4, has_prev=False, has_next=True,
               prev_num=None, next_num=2, total=len(items))


# Each entry: label -> (template, extra context)
PREVIEWS = {
    "Home / dashboard": ("home/home.html", dict(
        currentuser=USER, isEmailVerified=False, isDiscordLinked=True,
        membershipValue=2, friends=FRIENDS, friendcount=len(FRIENDS),
        recentlyplayed=PLACES, recentlyplayedcount=len(PLACES))),

    "Home (all alerts)": ("home/home.html", dict(
        currentuser=USER, isEmailVerified=False, isDiscordLinked=False,
        membershipValue=3, friends=FRIENDS[:3], friendcount=3,
        recentlyplayed=PLACES[:2], recentlyplayedcount=2)),

    "Home (empty state)": ("home/home.html", dict(
        currentuser=USER, isEmailVerified=True, isDiscordLinked=True,
        membershipValue=0, friends=[], friendcount=0,
        recentlyplayed=[], recentlyplayedcount=0)),

    "Login": ("login/login.html", dict(loginEnabled=True)),
    "Login (disabled)": ("login/login.html", dict(loginEnabled=False)),
    "Signup": ("signup/signup.html", dict(SignupEnabled=True)),
    "Password reset request": ("login/send_reset.html", {}),
    "Password reset": ("login/reset_password.html", dict(
        AllLinkedEmails=[Obj(user=Obj(id=1, username="builderman")),
                         Obj(user=Obj(id=2, username="altaccount"))])),
    "Two-factor prompt": ("login/totpvalidate.html", {}),

    "Games list": ("games/index.html", dict(
        currentuser=USER, GameLookupResults=PLACES, SearchQuery=None,
        GameLookupResultsBackendResult=paginate(PLACES))),

    "404": ("404.html", dict(currentuser=USER)),
    "403": ("403.html", dict(currentuser=USER)),
    "405": ("405.html", dict(currentuser=USER)),
    "500": ("500.html", dict(currentuser=USER, page="/some/route",
            error=Obj(type="ValueError", value="example",
                      traceback="Traceback (most recent call last):\n  ...")),),
    "500 (debug mode)": ("500.html", dict(currentuser=USER, page="/some/route",
                         error=Obj(type="ValueError", value="example",
                                   traceback="Traceback (most recent call last):\n"
                                             "  File \"app/routes/asset.py\", line 42\n"
                                             "    raise ValueError('example')\n"
                                             "ValueError: example"),
                         _debug=True)),

    "Terms": ("terms.html", dict(currentuser=USER)),
    "Privacy": ("privacy.html", dict(currentuser=USER)),
    "About": ("about.html", dict(currentuser=USER)),
    "Downloads": ("downloads.html", dict(currentuser=USER)),
    "Drivers": ("drivers.html", dict(currentuser=USER)),
}


# ---------------------------------------------------------------------------
# Template globals the real app provides
# ---------------------------------------------------------------------------

app.jinja_env.globals.update(
    csrf_token=lambda: "preview-csrf-token",
    round=lambda v, n=0: round(v, n) if isinstance(v, (int, float)) else 0,
    len=lambda v: len(v) if hasattr(v, "__len__") else 0,
    b64decode=lambda v: b"",
    ConvertDatetimeToDayMonthYear=lambda d: d.strftime("%d/%m/%Y")
        if hasattr(d, "strftime") else "01/01/2026",
    datetime_utcnow=lambda: NOW,
)


@app.context_processor
def inject_defaults():
    ctx = dict(BRANDING)
    ctx.update(
        BuildVersionDontGetThisMixedUpCuh="preview",
        turnstilekey="1x00000000000000000000AA",   # Cloudflare's always-passes test key
        website_wide_message=None,
    )
    return ctx


# ---------------------------------------------------------------------------
# Placeholder images, so avatars and game icons are not broken squares
# ---------------------------------------------------------------------------

PALETTE = ["#23d3ee", "#8b7cff", "#2fd07a", "#ffb020", "#ff5f6b", "#45b7ff"]


def svg_placeholder(seed, w, h, label=None, kind="avatar"):
    colour = PALETTE[abs(hash(str(seed))) % len(PALETTE)]
    if kind == "avatar":
        inner = (
            f'<circle cx="{w/2}" cy="{h*0.36}" r="{min(w,h)*0.18}" fill="{colour}"/>'
            f'<rect x="{w*0.3}" y="{h*0.55}" width="{w*0.4}" height="{h*0.3}" '
            f'rx="{w*0.05}" fill="{colour}"/>'
        )
    else:
        inner = (
            f'<rect x="{w*0.15}" y="{h*0.15}" width="{w*0.7}" height="{h*0.7}" '
            f'rx="{w*0.08}" fill="{colour}" opacity="0.85"/>'
        )
    text = ""
    if label:
        text = (f'<text x="50%" y="94%" text-anchor="middle" fill="#a5aec0" '
                f'font-family="sans-serif" font-size="{max(8, w*0.1)}">{label}</text>')
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" '
        f'viewBox="0 0 {w} {h}"><rect width="{w}" height="{h}" fill="#1a1e26"/>'
        f"{inner}{text}</svg>"
    )


@app.route("/Thumbs/<path:whatever>")
def thumbs(whatever):
    w = request.args.get("x", 100, type=int)
    h = request.args.get("y", 100, type=int)
    seed = request.args.get("userId") or request.args.get("assetId") or whatever
    kind = "place" if "Place" in whatever or "Asset" in whatever else "avatar"
    return Response(svg_placeholder(seed, min(w, 512), min(h, 512), kind=kind),
                    mimetype="image/svg+xml")


@app.route("/v1/heartbeat")
def heartbeat():
    # global.js polls this; keep it happy so the page does not reload.
    return {"success": "true"}


# ---------------------------------------------------------------------------
# Index + render routes
# ---------------------------------------------------------------------------

INDEX = """<!doctype html><html data-bs-theme="dark"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Theme preview</title>
<link href="/static/css/theme.css" rel="stylesheet">
<link href="/static/css/global.css" rel="stylesheet">
<style>
 body{padding:2.5rem 1.5rem;background:var(--vx-bg);color:var(--vx-text)}
 .wrap{max-width:880px;margin:0 auto}
 h1{font-size:2rem;background:var(--vx-gradient);-webkit-background-clip:text;
    background-clip:text;-webkit-text-fill-color:transparent;margin-bottom:.25rem}
 .sub{color:var(--vx-text-muted);margin-bottom:2rem}
 .grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(240px,1fr));gap:.75rem}
 a.card{display:block;padding:.9rem 1.1rem;background:var(--vx-surface);
   border:1px solid var(--vx-border);border-radius:var(--vx-radius);
   color:var(--vx-text);text-decoration:none;transition:var(--vx-transition)}
 a.card:hover{border-color:var(--vx-accent);transform:translateY(-2px);
   box-shadow:var(--vx-shadow)}
 .tip{margin-top:2rem;padding:1rem 1.25rem;background:var(--vx-accent-soft);
   border:1px solid var(--vx-accent);border-radius:var(--vx-radius);
   color:var(--vx-text);font-size:.9rem}
 code{color:var(--vx-accent);font-family:ui-monospace,monospace}
 .swatches{display:flex;flex-wrap:wrap;gap:.5rem;margin:1.5rem 0 0}
 .sw{width:64px;text-align:center;font-size:.65rem;color:var(--vx-text-dim)}
 .sw i{display:block;height:44px;border-radius:var(--vx-radius-sm);
   border:1px solid var(--vx-border);margin-bottom:.25rem}
</style></head><body><div class="wrap">
<h1>{{ SITE_NAME }} theme preview</h1>
<p class="sub">Rendered from the real templates with mock data &mdash; no database required.</p>
<div class="grid">
{% for label in labels %}<a class="card" href="/p/{{ loop.index0 }}">{{ label }}</a>{% endfor %}
</div>
<div class="swatches">
{% for n in swatches %}<div class="sw"><i style="background:var({{ n }})"></i>{{ n.replace('--vx-','') }}</div>{% endfor %}
</div>
<div class="tip">
Edit <code>app/static/css/theme.css</code> (or <code>THEME_OVERRIDES</code> in
<code>config.py</code>) and refresh &mdash; changes appear immediately.
</div>
</div></body></html>"""


@app.route("/")
def index():
    swatches = ["--vx-bg", "--vx-surface", "--vx-surface-2", "--vx-surface-3",
                "--vx-accent", "--vx-accent-2", "--vx-success", "--vx-danger",
                "--vx-warning", "--vx-info", "--vx-text", "--vx-text-muted"]
    from flask import render_template_string
    return render_template_string(INDEX, labels=list(PREVIEWS.keys()),
                                  swatches=swatches, **BRANDING)


@app.route("/p/<int:idx>")
def preview(idx):
    items = list(PREVIEWS.items())
    if idx < 0 or idx >= len(items):
        abort(404)
    label, (template, ctx) = items[idx]
    ctx = dict(ctx)
    # "500 (debug mode)" flips DEBUG so the traceback panel is visible.
    debug = ctx.pop("_debug", False)
    old = app.config["DEBUG"]
    app.config["DEBUG"] = debug
    try:
        html = render_template(template, **ctx)
    finally:
        app.config["DEBUG"] = old

    bar = f"""<div style="position:fixed;bottom:0;left:0;right:0;z-index:99999;
      background:#14171d;border-top:1px solid #262c36;padding:.4rem .8rem;
      font:500 12px/1.4 system-ui,sans-serif;color:#a5aec0;
      display:flex;gap:1rem;align-items:center">
      <a href="/" style="color:#23d3ee;text-decoration:none">&larr; All pages</a>
      <span style="color:#6e7891">{label} &middot; {template}</span></div>
      <div style="height:34px"></div>"""
    return html.replace("</body>", bar + "</body>") if "</body>" in html else html + bar


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    print("\n  Theme preview")
    print(f"  templates : {PAGES}")
    print(f"  static    : {STATIC}")
    print(f"\n  http://localhost:{port}\n")
    app.run(host="0.0.0.0", port=port, debug=False)
