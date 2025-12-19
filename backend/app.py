from flask import Flask, request, render_template, jsonify
import sqlite3, time

app = Flask(__name__, template_folder="../templates")

DB_PATH = "database.db"
COOLDOWN_SECONDS = 300  # 5 minutes


def db():
    return sqlite3.connect(DB_PATH)


@app.route("/api/metrics", methods=["POST"])
def metrics():
    data = request.json
    server = data["server"]
    cpu = data["cpu"]
    now = int(time.time())

    con = db()
    cur = con.cursor()

    # last resolved fix (for cooldown)
    cur.execute("""
        SELECT created_at FROM alerts
        WHERE server=? AND status='RESOLVED'
        ORDER BY id DESC LIMIT 1
    """, (server,))
    last = cur.fetchone()

    allow_fix = True
    if last and now - last[0] < COOLDOWN_SECONDS:
        allow_fix = False

    if cpu > 80:
        status = "ALERT"
        action = "FIX" if allow_fix else None
    else:
        status = "OK"
        action = None

    cur.execute("""
        INSERT INTO alerts (server, cpu, status, action, created_at)
        VALUES (?, ?, ?, ?, ?)
    """, (server, cpu, status, action, now))

    con.commit()
    con.close()

    return jsonify({"status": status})


@app.route("/")
def dashboard():
    con = db()
    rows = con.execute(
        "SELECT * FROM alerts ORDER BY id DESC"
    ).fetchall()
    con.close()
    return render_template("dashboard.html", rows=rows)


@app.route("/api/commands/<server>")
def commands(server):
    con = db()
    cur = con.cursor()

    cur.execute("""
        SELECT id FROM alerts
        WHERE server=? AND action='FIX'
        ORDER BY id ASC LIMIT 1
    """, (server,))
    row = cur.fetchone()

    if row:
        cur.execute("""
            UPDATE alerts
            SET action='DONE', status='RESOLVED'
            WHERE id=?
        """, (row[0],))
        con.commit()
        con.close()
        return jsonify({"action": "FIX"})

    con.close()
    return jsonify({"action": "NONE"})


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)

