"""Mesmo login de laboratório, agora com consulta parametrizada (corrigido).

Uso apenas educacional. Rode em localhost.

    python app.py

Depois abra http://127.0.0.1:8001 e use admin / senha-de-teste.
A entrada do usuário deixa de ser interpretada como código SQL.

Nota de produção: aqui a senha fica em texto puro para manter o exemplo curto.
Em um sistema real, armazene apenas o hash (argon2, bcrypt ou scrypt) e compare
o hash, nunca a senha em claro.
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
  <h1>Login - app corrigido (consulta parametrizada)</h1>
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

        # CORREÇÃO: consulta parametrizada. O banco trata os valores como dados,
        # nunca como parte da instrução SQL.
        sql = "SELECT id, username FROM users WHERE username = ? AND password = ?"
        try:
            row = DB.execute(sql, (username, password)).fetchone()
        except sqlite3.Error:
            self._send(500, PAGE.format(msg="<p>Erro ao consultar o banco.</p>"))
            return

        if row:
            msg = f"<p>Bem-vindo, {html.escape(row[1])}! Login realizado.</p>"
        else:
            msg = "<p>Usuário ou senha inválidos.</p>"
        self._send(200, PAGE.format(msg=msg))

    def log_message(self, *args):
        pass


if __name__ == "__main__":
    print("App CORRIGIDO rodando em http://127.0.0.1:8001 (somente laboratorio)")
    HTTPServer(("127.0.0.1", 8001), Handler).serve_forever()
