from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <h1>Welcome to My First AWS EC2 Application!</h1>
    <p>Application deployed successfully.</p>
    """

@app.route("/about")
def about():
    return """
    <h2>About</h2>
    <p>This is my first Python Flask application deployed on AWS EC2.</p>
    """

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)