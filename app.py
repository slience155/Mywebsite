from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <html>
    <head>
        <title>My First Website</title>
    </head>
    <body style="background:#101827; color:black; text-align:center; padding:100px;">
        <h1>Welcome to My Website!</h1>
        <h2>Created by Vikrant</h2>
        <p>This is my first website using Python.</p>
    </body>
    </html>
    """

if __name__ == "__main__":
    app.run(debug=True)
