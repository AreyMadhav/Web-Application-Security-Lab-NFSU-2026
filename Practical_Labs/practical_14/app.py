from flask import Flask, request, url_for, render_template_string
import secrets

app = Flask(__name__)

# In-memory "database"
users = {
    "victim@example.com": {"password": "secret123", "token": None}
}

@app.route("/")
def index():
    return '''
    <h2>Vulnerable Host Header Lab</h2>
    <p><a href="/forgot">Forgot Password</a></p>
    <p><a href="/reset">Reset Password (needs token)</a></p>
    '''

@app.route("/forgot", methods=["GET", "POST"])
def forgot():
    if request.method == "POST":
        email = request.form.get("email")
        if email in users:
            token = secrets.token_urlsafe(16)
            users[email]["token"] = token

            # VULNERABLE LINE - uses Host header from the request
            reset_link = url_for("reset", token=token, _external=True)

            return f'''
            <h3>Password reset link generated (simulating email)</h3>
            <p><b>Reset Link:</b> <a href="{reset_link}">{reset_link}</a></p>
            <p style="color:red"><b>Notice the domain in the link!</b></p>
            <pre>{reset_link}</pre>
            '''
        return "Email not found", 404

    return '''
    <h3>Forgot Password</h3>
    <form method="POST">
        Email: <input type="email" name="email" value="victim@example.com">
        <button type="submit">Send Reset Link</button>
    </form>
    '''

@app.route("/reset")
def reset():
    token = request.args.get("token")
    for email, data in users.items():
        if data["token"] == token:
            return f"<h3>Valid token for {email}</h3><p>You can now set a new password (demo only).</p>"
    return "Invalid or expired token", 400

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
