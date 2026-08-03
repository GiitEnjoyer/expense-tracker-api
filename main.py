import argparse
from http.server import ThreadingHTTPServer

from app.server import make_handler

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--port", type=int, default=8000)
    parser.add_argument("--db", default="expenses.db")
    args = parser.parse_args()

    handler = make_handler(args.db)
    server = ThreadingHTTPServer(("0.0.0.0", args.port), handler)
    print(f"expense-tracker-api on http://localhost:{args.port} (db: {args.db})")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        server.shutdown()
