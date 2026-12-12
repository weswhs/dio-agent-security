"""Login de laboratório com SQL Injection (vulnerável de propósito).

Uso apenas educacional. Rode em localhost e nunca exponha este app na internet.

    python app.py

Depois abra http://127.0.0.1:8000 e use admin / senha-de-teste.
A falha está na consulta SQL montada por concatenação (linha marcada abaixo).
"""

import html
import sqlite3
import urllib.parse
from http.server import BaseHTTPRequestHandler, HTTPServer

DB = sqlite3.connect(":memory:", check_same_thread=False)
DB.execute("CREATE TABLE users (id INTEGER PRIMARY KEY, username TEXT, password TEXT)")
DB.execute(
    "INSERT INTO users (username, password) VALUES (?, ?)",
    ("admin", "senha-de-teste"),
)
DB.commit()

PAGE = """<!doctype html>
<html lang="pt-BR">
<head><meta charset="utf-8"><title>Login (laboratorio)</title></head>
<body>
  <h1>Login - app vulnerável (SQL Injection)</h1>
  <form method="post" action="/login">
    <label>Usuário <input name="username"></label><br>
    <label>Senha <input name="password" type="password"></label><br>
    <button type="submit">Entrar</button>
  </form>
  {msg}
</body>
</html>"""


class Handler(BaseHTTPRequestHandler):
    def _send(self, code, body):
        data = body.encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def do_GET(self):
        self._send(200, PAGE.format(msg=""))

    def do_POST(self):
        if self.path != "/login":
            self._send(404, "Not found")
            return

        length = int(self.headers.get("Content-Length", "0"))
        fields = urllib.parse.parse_qs(self.rfile.read(length).decode("utf-8"))
        username = fields.get("username", [""])[0]
        password = fields.get("password", [""])[0]

        # VULNERABILIDADE (CWE-89): a entrada do usuário é concatenada na consulta.
        sql = (
            "SELECT id, username FROM users "
            f"WHERE username = '{username}' AND password = '{password}'"
        )
        try:
            row = DB.execute(sql).fetchone()
        except sqlite3.Error as exc:
            self._send(500, PAGE.format(msg=f"<p>Erro de SQL: {html.escape(str(exc))}</p>"))
            return

        if row:
            msg = f"<p>Bem-vindo, {html.escape(row[1])}! Login realizado.</p>"
        else:
            msg = "<p>Usuário ou senha inválidos.</p>"
        self._send(200, PAGE.format(msg=msg))

    def log_message(self, *args):
        pass


if __name__ == "__main__":
    print("App VULNERÁVEL rodando em http://127.0.0.1:8000 (somente laboratorio)")
    HTTPServer(("127.0.0.1", 8000), Handler).serve_forever()
