"""Servidor HTTP local para servir payload."""

import http.server
import os
import mimetypes

PORT = 8080
PAYLOAD_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "payload")


class RangeHTTPRequestHandler(http.server.SimpleHTTPRequestHandler):
    """Manejador con soporte de range requests para video."""

    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=PAYLOAD_DIR, **kwargs)

    def do_GET(self):
        path = self.translate_path(self.path)

        if not os.path.isfile(path):
            return super().do_GET()

        range_header = self.headers.get('Range')
        if not range_header:
            return super().do_GET()

        try:
            file_size = os.path.getsize(path)
            range_spec = range_header.replace('bytes=', '')
            start_str, end_str = range_spec.split('-')
            start = int(start_str) if start_str else 0
            end = int(end_str) if end_str else file_size - 1
            end = min(end, file_size - 1)
            length = end - start + 1

            content_type, _ = mimetypes.guess_type(path)
            if not content_type:
                content_type = 'application/octet-stream'

            self.send_response(206)
            self.send_header('Content-Type', content_type)
            self.send_header('Content-Range', f'bytes {start}-{end}/{file_size}')
            self.send_header('Content-Length', str(length))
            self.send_header('Accept-Ranges', 'bytes')
            self.end_headers()

            with open(path, 'rb') as f:
                f.seek(start)
                self.wfile.write(f.read(length))
        except Exception:
            return super().do_GET()

    def log_message(self, format, *args):
        msg = str(args[0]) if args else ''
        if '/favicon' not in msg:
            print(f"  {msg}")

    def handle_one_request(self):
        try:
            super().handle_one_request()
        except (ConnectionResetError, ConnectionAbortedError, BrokenPipeError):
            pass


def main():
    server = http.server.ThreadingHTTPServer(("", PORT), RangeHTTPRequestHandler)
    print(f"Servidor activo en: http://localhost:{PORT}")
    print(f"Sirviendo archivos desde: {PAYLOAD_DIR}")
    print(f"Presiona Ctrl+C para detener el servidor\n")

    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nServidor detenido.")
        server.shutdown()


if __name__ == "__main__":
    main()
