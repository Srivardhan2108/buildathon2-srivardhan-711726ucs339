from flask import Flask

app = Flask(__name__)


@app.route("/")
def home():
    return """
    <h1>Home</h1>
    <p><a href='/square/7'>Square of 7</a></p>
    <p><a href='/square/12'>Square of 12</a></p>
    <p><a href='/cube/3'>Cube of 3</a></p>
    """


@app.route("/square/<int:n>")
def square(n):
    return f"<h1>{n} × {n} = {n * n}</h1><p><a href='/'>Home</a></p>"


@app.route("/cube/<int:n>")
def cube(n):
    return f"<h1>{n} × {n} × {n} = {n * n * n}</h1><p><a href='/'>Home</a></p>"


if __name__ == "__main__":
    app.run(debug=True, port=8000)