from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <html>
        <head>
            <title>Python Web App</title>
        </head>
        <body style="font-family: Arial;">
            <h1>🚀 Python Web App Running in Docker</h1>
            <p>Deployed by DevOps Engineer</p>
        </body>
    </html>
    """

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
