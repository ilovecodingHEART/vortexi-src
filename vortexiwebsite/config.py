from apscheduler.jobstores.redis import RedisJobStore
import pytz
import redis
# if u are transphobic u are strictly forbidden from using this!
class Config:
    FLASK_SESSION_KEY : str = "PleaseReplaceMeOneDay!"
    AuthorizationKey : str = "PleaseReplaceMeOneDay!"
    SQLALCHEMY_DATABASE_URI : str = "postgresql://syntax:gay@localhost:5432/syntaxdb"
    
    SCHEDULER_JOBSTORES = {
        'default': RedisJobStore(host='localhost', port=6379, db=0)
    }
    SCHEDULER_TIMEZONE : pytz.timezone = pytz.utc

    REDIS_CLIENT = redis.Redis(host="127.0.0.1", port=6379, db=0, decode_responses=True)

    FLASK_LIMITED_STORAGE_URI : str = "redis://localhost:6379/0"
    BaseDomain : str = "vortexi.cc"
    BaseURL : str = f"https://www.{BaseDomain}"

    # ==================================================================
    # BRANDING / THEME
    # Everything a rehoster needs to make the site their own lives here.
    # These are injected into every template by app/__init__.py, so you
    # should not have to touch any HTML to rebrand.
    # ==================================================================

    # Shown in the navbar wordmark, <title>, auth pages and the footer.
    SITE_NAME : str = "Vortexi"
    # One-liner under the logo on login/signup.
    SITE_TAGLINE : str = "relive childhood memories with freedom"
    # Used for link previews (og:description).
    SITE_DESCRIPTION : str = "relive childhood memories with freedom"

    # Community invite. Set to "" to hide every Discord link in the UI.
    DISCORD_INVITE_URL : str = ""

    # Where the bootstrapper / studio downloads are served from.
    # Must end with a trailing slash.
    SETUP_CDN_URL : str = f"https://setup.{BaseDomain}/"

    # Optional wordmark image. If set (e.g. "/static/img/VortexiLogo.png")
    # it replaces the text wordmark in the navbar.
    SITE_LOGO_URL : str = ""
    SITE_FAVICON_URL : str = "/static/img/vortex.ico"
    # Artwork beside the login/signup form.
    SITE_AUTH_IMAGE_URL : str = "/static/img/LoginImage2.png"

    # Footer copyright line. {year} and {site} are substituted.
    SITE_FOOTER_NOTE : str = "{site} is not affiliated with Roblox Corporation."

    # ---- Colour overrides ----
    # Any CSS custom property defined in static/css/theme.css can be
    # overridden here without editing the stylesheet. Emitted as a :root
    # block after theme.css loads, so these always win.
    #
    #   THEME_OVERRIDES = {
    #       "--vx-accent": "#ff6b35",
    #       "--vx-accent-2": "#ffb020",
    #       "--vx-bg": "#0a0a0a",
    #   }
    THEME_OVERRIDES : dict[str, str] = {}


    CloudflareTurnstileSiteKey : str = "0x4AAAAAABQup2-ddXh4IHmv"
    CloudflareTurnstileSecretKey : str = "0x4AAAAAABQup8x54tvuzF_gqlubefQV7y4"

    DISCORD_CLIENT_ID : str = 1363965818328580157
    DiscordBotToken : str = "PleaseReplaceMeOneDay!"
    DISCORD_CLIENT_SECRET : str = "PleaseReplaceMeOneDay!"
    DISCORD_REDIRECT_URI : str = f"https://www.{BaseDomain}/settings/discord_handler"
    DISCORD_AUTHORIZATION_BASE_URL : str = "https://discord.com/api/oauth2/authorize"

    DISCORD_BOT_AUTHTOKEN : str = "PleaseReplaceMeOneDay!"
    DISCORD_BOT_AUTHORISED_IPS : list[str] = ["127.0.0.1", "23.136.44.116", "2602:f6b7:0:7::a"]

    DISCORD_ADMIN_LOGS_WEBHOOK : str = "PleaseReplaceMeOneDay!"

    MAILJET_APIKEY : str = "PleaseReplaceMeOneDay!"
    MAILJET_SECRETKEY : str = "PleaseReplaceMeOneDay!"
    MAILJET_NOREPLY_SENDER : str = "no-reply@vortexi.cc"
    MAILJET_DONATION_TEMPLATE_ID : int = 6984478
    MAILJET_EMAILVERIFY_TEMPLATE_ID : int = 6932923
    MAILJET_PASSWORDRESET_TEMPLATE_ID : int = 6932939

    KOFI_VERIFICATION_TOKEN : str = "PleaseReplaceMeOneDay!"
    KOFI_ENABLED : bool = True

    VERIFIED_EMAIL_REWARD_ASSET : int = 197

    ASSETMIGRATOR_ROBLOSECURITY : str = ""
    ASSETMIGRATOR_USE_PROXIES : bool = False
    ASSETMIGRATOR_PROXY_LIST_LOCATION = "./example_file.txt"

    RSA_PRIVATE_KEY_PATH : str = "./app/files/rsa_private_1024.pem"
    RSA_PRIVATE_KEY_PATH2 : str = "./app/files/rsa_private_2048.pem"

    USE_LOCAL_STORAGE : bool = False
    # no use
    AWS_ACCESS_KEY : str = "PleaseReplaceMeOneDay!"
    AWS_SECRET_KEY : str = "PleaseReplaceMeOneDay!+SqFlWiud"
    AWS_S3_BUCKET_NAME : str = "PleaseReplaceMeOneDay!"
    AWS_S3_DOWNLOAD_CACHE_DIR : str = "./download_cache"
    AWS_REGION_NAME : str = "eu-north-1"
    AWS_S3_CACHE_LIFETIME = 3600
    

    r : str = "sussybakaamongus.s3.eu-north-1.amazonaws.com"
    CDN_URL : str = f"https://{r}" if not USE_LOCAL_STORAGE else f"{BaseURL}/cdn_local"

    SWITCH_TO_ARGON_PASSWORD_HASH : bool = True

    DISCOURSE_SSO_ENABLED : bool = False
    DISCOURSE_FORUM_BASEURL : str = ""
    DISCOURSE_SECRET_KEY : str = ""

    ADMIN_GROUP_ID : int = 1
    FILTER_DISCORD_WEBHOOK : str = "PleaseReplaceMeOneDay!"
    ITEMRELEASER_DISCORD_WEBHOOK : str = "PleaseReplaceMeOneDay!"
    ITEMRELEASER_ITEM_PING_ROLE_ID : int = 1364011164387770553

    WTF_CSRF_HEADERS : list[str] = ["x-csrf-token", "X-CSRFToken", "X-CSRF-Token"]

    PROMETHEUS_ENABLED : bool = False
    PROMETHEUS_ALLOWED_IPS : list[str] = ["127.0.0.1"]

    CHEATER_REPORTS_DISCORD_WEBHOOK : str = "PleaseReplaceMeOneDay!"

    ROLIMONS_API_ENABLED : bool = False
    ROLIMONS_API_KEY : str = "ExampleKey" # this isnt needed if rolimons api is set to false

    GAMESERVER_COMM_PRIVATE_KEY_LOCATION : str = "./app/files/rsa_private_gameserver.pem"

    CRYPTOMUS_PAYMENT_ENABLED : bool = True
    CRYPTOMUS_MERCHANT_ID : str = ""
    CRYPTOMUS_API_KEY : str = ""

    IPAPI_AUTH_KEY : str = "xxxxxxxxx" # obtain your own at ipapi.is
    IPAPI_CACHE_LIFETIME : int = 60 * 60 * 24
    DEBUG_IPS : list[str] = ["0.0.0.0", "127.0.0.1"]

