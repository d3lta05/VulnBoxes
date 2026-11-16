"""
Pinecrest LabelForge (DEV) - shipping label preview service
INTENTIONALLY VULNERABLE: server-side template injection (Jinja2).
"""
from flask import Flask, request, render_template, render_template_string

app = Flask(__name__)


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/preview")
def preview():
    recipient = request.args.get("recipient", "")
    address = request.args.get("address", "")
    # VULN: user input is concatenated INTO the template source, so Jinja
    # evaluates anything inside {{ }}. Try recipient={{7*7}}.
    label = ("<div class='label'><b>SHIP TO:</b><br>" + recipient +
             "<br>" + address + "<br><small>Pinecrest Logistics</small></div>")
    return render_template_string(
        "{% extends 'base.html' %}{% block content %}<h2>Label preview</h2>"
        + label + "<p><a href='/'>&larr; back</a></p>{% endblock %}")


@app.route("/health")
def health():
    return {"status": "ok", "service": "labelforge", "env": "dev"}


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
