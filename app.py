import hashlib
import os

from dotenv import load_dotenv
from flask import Flask, render_template_string

CODE_HASH = "1c070c1019060dfff0be942dda207a436ef87c83951f2e4f752480cfe3b03288"

PAGE = """
<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Mission: Deploy</title>
  <style>
    * { box-sizing: border-box; }
    body { margin: 0; background: white; color: #1E1E1E;
           font: 1rem/1.6 system-ui, sans-serif; }
    .stripe { height: 6px; display: flex; }
    .stripe span { flex: 1; }
    main { max-width: 680px; margin: 4rem auto; padding: 1.5rem; }
    h1 { color: #4285F4; font-size: clamp(2rem, 5vw, 3rem); }
    .status { border: 2px solid #EA4335; padding: 1.25rem;
              border-radius: 12px; background: #fff5f4; }
    .status strong { color: #a5231b; }
    .success { border-color: #34A853; background: #effaf2; }
    .success strong { color: #176b32; }
    .progress { display: flex; gap: 8px; padding: 0; list-style: none; }
    .progress li { flex: 1; text-align: center; padding: 12px 4px;
                   border-top: 5px solid #F9AB00; background: #fff7e3; }
    .progress.done li { border-color: #34A853; background: #effaf2; }
  </style>
</head>
<body>
  <div class="stripe" aria-hidden="true">
    <span style="background:#4285F4"></span>
    <span style="background:#EA4335"></span>
    <span style="background:#F9AB00"></span>
    <span style="background:#34A853"></span>
  </div>
  <main>
    <p>MISSION CONTROL</p>
    <h1>Mission: Deploy</h1>
    <h2>Team {{ team }}</h2>
    <section class="status {{ 'success' if deployed else '' }}">
      <strong>{{ 'Deployed' if deployed else 'Launch locked' }}</strong>
      <p>{{ 'Mission complete. Your app is live!' if deployed else 'Complete the missions to unlock launch.' }}</p>
    </section>
    <h2>Mission progress</h2>
    <ol class="progress {{ 'done' if deployed else '' }}">
      {% for mission in range(1, 5) %}
      <li>M{{ mission }}<br>{{ 'Done' if deployed else 'Pending' }}</li>
      {% endfor %}
    </ol>
  </main>
</body>
</html>
"""


def create_app(settings):
    app = Flask(__name__)
    team = settings["TEAM_NAME"]
    code = settings.get("LAUNCH_CODE", "")
    deployed = hashlib.sha256(code.encode()).hexdigest() == CODE_HASH

    @app.get("/")
    def home():
        return render_template_string(PAGE, team=team, deployed=deployed)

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
