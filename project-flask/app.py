"""
Campus Lost & Found Board — Buildathon 2 Flask Project

Run (terminal inside the project-flask folder):
    python app.py
Then open http://127.0.0.1:8000   (Ctrl+C to stop)
"""
from flask import Flask, redirect, render_template, request, url_for

app = Flask(__name__)

# Pre-loaded sample posts so the board looks alive right away
posts = [
    {
        "id": 1,
        "status": "Lost",
        "item": "Blue Water Bottle",
        "location": "Main Canteen",
        "contact": "CSE Block · Room 204",
        "claimed": False,
    },
    {
        "id": 2,
        "status": "Found",
        "item": "Casio Scientific Calculator",
        "location": "Central Library (2nd Floor)",
        "contact": "Library Help Desk",
        "claimed": False,
    },
]
next_id = 3


@app.route("/")
def home():
    selected = request.args.get("filter", "all")
    if selected == "lost":
        visible = [p for p in posts if p["status"] == "Lost"]
    elif selected == "found":
        visible = [p for p in posts if p["status"] == "Found"]
    else:
        visible = posts

    lost_count = sum(1 for p in posts if p["status"] == "Lost" and not p["claimed"])
    found_count = sum(1 for p in posts if p["status"] == "Found" and not p["claimed"])

    return render_template(
        "index.html",
        posts=list(reversed(visible)),
        selected=selected,
        lost_count=lost_count,
        found_count=found_count,
    )


@app.route("/add", methods=["POST"])
def add():
    global next_id
    item = request.form.get("item", "").strip()
    status = request.form.get("status", "Lost")
    location = request.form.get("location", "").strip()
    contact = request.form.get("contact", "").strip()

    if item and location and contact:
        posts.append({
            "id": next_id,
            "status": status,
            "item": item,
            "location": location,
            "contact": contact,
            "claimed": False,
        })
        next_id += 1
    return redirect(url_for("home"))


@app.route("/claim/<int:post_id>", methods=["POST"])
def claim(post_id):
    for p in posts:
        if p["id"] == post_id:
            p["claimed"] = not p["claimed"]
            break
    return redirect(url_for("home"))


@app.route("/about")
def about():
    return render_template("about.html")


if __name__ == "__main__":
    app.run(debug=True, port=8000)