
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import json
import threading

from config import API_HOST, API_PORT

state = {
    "running": False,
    "count": 0
}

state_lock = threading.Lock()


def get_state():
    with state_lock:
        return state.copy()


def set_running(value):
    with state_lock:
        state["running"] = value

        if not value:
            state["count"] = 0


def set_ai_count(count):
    with state_lock:
        state["count"] = max(0, count)


class APIHandler(BaseHTTPRequestHandler):

    def send_json(self, data, status=200):
        response = json.dumps(data).encode("utf-8")

        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Headers", "Content-Type")
        self.send_header("Access-Control-Allow-Methods", "GET, POST, OPTIONS")
        self.end_headers()

        self.wfile.write(response)

    def do_OPTIONS(self):
        self.send_json({"success": True})

    def do_GET(self):
        if self.path == "/api/status":
            self.send_json(get_state())
        else:
            self.send_json({"error": "Not Found"}, 404)

    def do_POST(self):

        if self.path in ["/api/start", "/api/stop"]:
            if self.path == "/api/start":
                set_running(True)
                self.send_json({
                    "success": True,
                    "message": "Started"
                })

            else:
                set_running(False)
                self.send_json({
                    "success": True,
                    "message": "Stopped"
                })

            return

        if self.path == "/api/ai":
            try:
                length = int(self.headers.get("Content-Length", 0))
                data = json.loads(self.rfile.read(length))

                count = data.get("count")

                if isinstance(count, bool) or not isinstance(count, int):
                    raise ValueError("count must be an integer")

                if count < 0:
                    raise ValueError("count must be non-negative")

                set_ai_count(count)

                self.send_json({
                    "success": True,
                    "count": count
                })

            except (ValueError, TypeError, json.JSONDecodeError):
                self.send_json({
                    "success": False,
                    "error": "Invalid data"
                }, 400)

            return

        self.send_json({"error": "Not Found"}, 404)

    def log_message(self, format, *args):
        print("[API]", format % args)


def start_server():
    server = ThreadingHTTPServer(
        (API_HOST, API_PORT),
        APIHandler
    )

    thread = threading.Thread(
        target=server.serve_forever,
        daemon=True
    )

    thread.start()

    print(f"API Server: http://0.0.0.0:{API_PORT}")

    return server

