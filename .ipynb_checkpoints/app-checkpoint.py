# app.py
import os
import logging
from urllib.parse import urljoin
import logging
from flask import Flask, request, Response

app = Flask(__name__)

logging.basicConfig(
    level=logging.INFO,
    format="%(levelname)s:%(message)s"
)
logger = logging.getLogger(__name__)

@app.route("/", defaults={"path": ""}, methods=["GET", "POST", "PUT", "PATCH", "DELETE", "OPTIONS"])
@app.route("/<path:path>", methods=["GET", "POST", "PUT", "PATCH", "DELETE", "OPTIONS"])
def catch_all(path):
    body = request.get_data(as_text=True)
    
    logger.info("----- Incoming Request -----")
    logger.info(f"Method: {request.method}")
    logger.info(f"Path: /{path}")
    logger.info(f"Headers: {dict(request.headers)}")
    logger.info(f"Body: {body}")
    logger.info("---------------------------")

    return Response("OK", status=200, mimetype="text/plain")


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 8888))
    logger.info(f"Starting Flask app on port {port}")
    app.run(host="0.0.0.0", port=port, debug=False)
