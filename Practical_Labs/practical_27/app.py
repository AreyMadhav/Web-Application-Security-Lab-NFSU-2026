
from flask import Flask, request, session, jsonify

app = Flask(__name__)
app.secret_key = "ctf-lab-secret"

users = {
    "admin": {
        "password": "admin123",
        "role": "admin"
    },
    "student": {
        "password": "student123",
        "role": "user"
    }
}

FLAG = "FLAG{BFLA_ADMIN_ACCESS_GRANTED}"

@app.route("/")
def index():
    return """
    <h2>Broken Access CTF Challenge</h2>
    <p>POST /login</p>
    <p>GET /dashboard</p>
    <p>GET /admin/flag</p>
    """

@app.route("/login", methods=["POST"])
def login():
    username = request.form.get("username")
    password = request.form.get("password")

    user = users.get(username)

    if user and user["password"] == password:
        session["username"] = username
        session["role"] = user["role"]

        return jsonify({
            "message": "Login successful",
            "username": username,
            "role": user["role"]
        })

    return jsonify({"error": "Invalid credentials"}), 401


@app.route("/dashboard")
def dashboard():
    if "username" not in session:
        return jsonify({"error": "Login required"}), 401

    return jsonify({
        "message": "Welcome to your dashboard",
        "username": session["username"],
        "role": session["role"]
    })


# VULNERABLE ENDPOINT
@app.route("/admin/flag")
def admin_flag():
    if "username" not in session:
        return jsonify({"error": "Login required"}), 401

    # Missing administrator role verification!
    return jsonify({
        "message": "Welcome to the admin panel",
        "flag": FLAG
    })


# SECURE VERSION
@app.route("/admin-fixed/flag")
def admin_flag_fixed():
    if "username" not in session:
        return jsonify({"error": "Login required"}), 401

    if session.get("role") != "admin":
        return jsonify({"error": "Forbidden: Admin access required"}), 403

    return jsonify({
        "message": "Authorized administrator",
        "flag": FLAG
    })


@app.route("/logout")
def logout():
    session.clear()
    return jsonify({"message": "Logged out"})


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)
