"""
🟢 EASY · Exercise F1: Two pages
Task: pages / and /about, each with a link to the other.

1. TYPE the two routes from 03-PRACTICE.md, Exercise F1, in the marked place below.
2. Run it (terminal in the practice/flask/f1_two_pages folder):
       python app.py
   Then open http://127.0.0.1:8000 . Stop with Ctrl+C.
3. "Your turn": make the change from the guide, so this file shows YOUR work.
4. Push your practice (see the end of 03-PRACTICE.md).
"""
from flask import Flask

app = Flask(__name__)


@app.route("/")
def home():
    return """
    <h1>🏠 Welcome to Srivardhan's Site</h1>
    <p>This is my home page for Buildathon 2 Exercise F1.</p>
    <p><a href="/about">About Me</a> · <a href="/contact">Contact</a></p>
    """


@app.route("/about")
def about():
    return """
    <h1>👤 About Me</h1>
    <p>Hi! I'm Srivardhan, building web apps with Flask at Buildathon 2.</p>
    <p><a href="/">Back to Home</a> · <a href="/contact">Contact</a></p>
    """


@app.route("/contact")
def contact():
    return """
    <h1>📬 Contact</h1>
    <p>Find my projects on GitHub: Srivardhan2108</p>
    <p><a href="/">Back to Home</a> · <a href="/about">About Me</a></p>
    """


if __name__ == "__main__":
    app.run(debug=True, port=8000)