"""Minimal API for DevOps presentation demo (CI/CD + containers)."""

from flask import Flask

app = Flask(__name__)


@app.route("/")
def home():
    return {
        "service": "demo-devops",
        "message": "Hello from the CI/CD demo",
        "topics": ["CI/CD", "Docker", "automation"],
    }


@app.route("/health")
def health():
    return {"status": "ok"}, 200
