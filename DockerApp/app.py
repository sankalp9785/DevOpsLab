from flask import Flask
import socket

app = Flask(__name__)

@app.route("/")
def home():
    return f"""
    <h1>DevOps Lab 6 - Kubernetes</h1>
    <h2>Rolling update completed successfully!</h2>
    <p>Application Version: 2.0</p>
    <p>Pod Hostname: {socket.gethostname()}</p>
    <p>Kubernetes Deployment and Scaling</p>
    """

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)