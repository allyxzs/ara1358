"""Local HTTP server: 127.0.0.1 only, standard library only."""
import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

from . import PORTA
from .core import DEMO_INPUT, explore, result_dict
from .web import PAGINA


def make_handler():
    class Handler(BaseHTTPRequestHandler):
        def log_message(self, *args):  # keep the terminal quiet
            pass

        def _send(self, status, body, content_type="application/json"):
            payload = body.encode("utf-8") if isinstance(body, str) else body
            self.send_response(status)
            self.send_header("Content-Type", content_type)
            self.send_header("Content-Length", str(len(payload)))
            self.end_headers()
            self.wfile.write(payload)

        def do_GET(self):
            path = self.path.split("?")[0]
            if path == "/":
                self._send(200, PAGINA, "text/html; charset=utf-8")
            elif path == "/api/health":
                self._send(200, '{"ok":true,"agente":"ara1358","porta":13580}')
            elif path == "/api/demo":
                self._send(200, json.dumps(result_dict(explore(DEMO_INPUT), DEMO_INPUT),
                                           ensure_ascii=False))
            else:
                self._send(404, json.dumps({"error": "not found"}))

        def do_POST(self):
            path = self.path.split("?")[0]
            if path != "/api/explore":
                self._send(404, json.dumps({"error": "not found"}))
                return
            try:
                length = min(int(self.headers.get("Content-Length") or 0), 1_048_576)
                data = json.loads(self.rfile.read(length).decode("utf-8"))
                self._send(200, json.dumps(result_dict(explore(data), data),
                                           ensure_ascii=False))
            except Exception as exc:  # validation / JSON errors -> 400
                self._send(400, json.dumps({"error": str(exc)}))

    return Handler


def create_server(port=PORTA):
    return ThreadingHTTPServer(("127.0.0.1", port), make_handler())


def serve():
    server = create_server()
    print(f"ARA 1358 — Craft Explorer at http://127.0.0.1:{PORTA}")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
