# ============================================================
#   Vexis Info Tool — Backend
#   Made by Vexirisk 
# ============================================================
import os
import json
from flask import Flask, Response, request, send_from_directory
from flask_cors import CORS
from iad_proto import VercelFFInfoService

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

app = Flask(__name__)
CORS(app)
app.json.sort_keys = False

info_service = VercelFFInfoService()

DEVELOPER = "Vexirisk"
SERVICE_NAME = "Vexis Info Tool API (Vercel Ready)"


def make_json_response(data: dict, status_code: int = 200) -> Response:
    body = json.dumps(data, indent=2, ensure_ascii=False)
    return Response(body, status=status_code, mimetype="application/json; charset=utf-8")


# ---------- Front-end ----------
@app.route("/", methods=["GET"])
def root():
    """Serve the Vexis Info Tool HTML front-end."""
    return send_from_directory(BASE_DIR, "index.html")


# ---------- API status ----------
@app.route("/api", methods=["GET"])
def api_status():
    return make_json_response({
        "service": SERVICE_NAME,
        "developer": DEVELOPER,
        "status": "online",
        "endpoint": "/info?uid={ff_uid}"
    })


# ---------- Player lookup ----------
@app.route("/info", methods=["GET", "POST"])
def get_player_info():
    if request.method == "POST" and request.is_json:
        payload = request.get_json(silent=True) or {}
        uid_str = str(payload.get("uid", "")).strip()
    else:
        uid_str = str(request.args.get("uid", "")).strip()

    if not uid_str or not uid_str.isdigit():
        return make_json_response({
            "status": "error",
            "developer": DEVELOPER,
            "message": "Valid numerical Free Fire UID is required (?uid=1704140050)"
        }, 400)

    try:
        data = info_service.lookup_player(int(uid_str))
        return make_json_response(data, 200)
    except ValueError as val_err:
        return make_json_response({
            "status": "error",
            "developer": DEVELOPER,
            "message": str(val_err)
        }, 404)
    except Exception as err:
        return make_json_response({
            "status": "error",
            "developer": DEVELOPER,
            "message": str(err)
        }, 500)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5003, debug=False)
