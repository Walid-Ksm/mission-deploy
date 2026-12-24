import hashlib
import os

from dotenv import load_dotenv
from flask import Flask, render_template

CODE_HASH = "1c070c1019060dfff0be942dda207a436ef87c83951f2e4f752480cfe3b03288"



def create_app(settings):
    app = Flask(__name__)
    team = settings["TEAM_NAME"]
    code = settings.get("LAUNCH_CODE", "")
    deployed = hashlib.sha256(code.encode()).hexdigest() == CODE_HASH

    @app.get("/")
    def home():
        return render_template("home.html", team=team, deployed=deployed)

    @app.get("/health")
    def health():
        return {"status": "ok"}

    return app


def read_settings():
    load_dotenv(override=False)
    settings = dict(os.environ)
    port = settings.get("PORT")
    if not port:
        raise ValueError("PORT is missing. Check that you have a .env file.")
    try:
        settings["PORT"] = int(port)
    except ValueError:
        raise ValueError("PORT must be a number.") from None
    if not settings.get("TEAM_NAME", "").strip():
        raise ValueError("TEAM_NAME is missing.")
    if not 1 <= settings["PORT"] <= 65535:
        raise ValueError("PORT must be between 1 and 65535.")
    settings.setdefault("HOST", "127.0.0.1")
    return settings


if __name__ == "__main__":
    try:
        settings = read_settings()
    except ValueError as error:
        raise SystemExit(str(error)) from None
    create_app(settings).run(host=settings["HOST"], port=settings["PORT"])
