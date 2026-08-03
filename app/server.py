import json
import re
from datetime import date
from http.server import BaseHTTPRequestHandler
from urllib.parse import urlparse, parse_qs

from app import db
from app.summary import build_summary

EXPENSE_ID_RE = re.compile(r"^/expenses/(\d+)$")


def make_handler(db_path="expenses.db"):
    class Handler(BaseHTTPRequestHandler):
        def _json(self, status, payload):
            body = json.dumps(payload, ensure_ascii=False).encode("utf-8")
            self.send_response(status)
            self.send_header("Content-Type", "application/json; charset=utf-8")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)

        def _read_json(self):
            length = int(self.headers.get("Content-Length", 0))
            if length == 0:
                return {}
            return json.loads(self.rfile.read(length))

        def log_message(self, fmt, *args):
            pass  # quiet by default, uncomment for debugging

        def do_GET(self):
            parsed = urlparse(self.path)
            qs = parse_qs(parsed.query)
            month = qs.get("month", [None])[0]

            with db.session(db_path) as conn:
                if parsed.path == "/expenses":
                    return self._json(200, db.list_expenses(conn, month))

                if parsed.path == "/summary":
                    expenses = db.list_expenses(conn, month)
                    return self._json(200, build_summary(expenses))

            self._json(404, {"error": "not found"})

        def do_POST(self):
            if self.path != "/expenses":
                return self._json(404, {"error": "not found"})

            try:
                payload = self._read_json()
            except json.JSONDecodeError:
                return self._json(400, {"error": "invalid JSON"})

            amount = payload.get("amount")
            category = payload.get("category")
            expense_date = payload.get("date") or date.today().isoformat()
            note = payload.get("note")

            if amount is None or category is None:
                return self._json(400, {"error": "amount and category are required"})

            try:
                with db.session(db_path) as conn:
                    expense_id = db.add_expense(conn, float(amount), category, expense_date, note)
            except (ValueError, TypeError) as e:
                return self._json(400, {"error": str(e)})

            self._json(201, {"id": expense_id})

        def do_DELETE(self):
            match = EXPENSE_ID_RE.match(self.path)
            if not match:
                return self._json(404, {"error": "not found"})

            expense_id = int(match.group(1))
            with db.session(db_path) as conn:
                deleted = db.delete_expense(conn, expense_id)

            if not deleted:
                return self._json(404, {"error": "no such expense"})
            self._json(200, {"deleted": expense_id})

    return Handler
