from flask import Flask, render_template
app = Flask("zarva", template_folder="templates", static_folder="static")

@app.route("/")
def home(): return render_template("home.html")
@app.route("/tasks")
def tasks(): return render_template("tasks.html")
@app.route("/invite")
def invite(): return render_template("invite.html")
@app.route("/gift")
def gift(): return render_template("gift.html")

if name == "main":
    app.run(host="0.0.0.0", port=3000, debug=True)
