from flask import Flask, render_template

# Initialize Flask app
app = Flask("zarva", template_folder="templates", static_folder="static")

# Home Page
@app.route("/")
def home():
    return render_template("home.html")

# Tasks Page
@app.route("/tasks")
def tasks():
    return render_template("tasks.html")

# Invite Page
@app.route("/invite")
def invite():
    return render_template("invite.html")

# Gift Page
@app.route("/gift")
def gift():
    return render_template("gift.html")

# Run App
if name == "main":
    app.run(host="0.0.0.0", port=3000, debug=True)
