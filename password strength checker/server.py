from flask import Flask, render_template, request
from main import get_password_analysis

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    analysis = None
    if request.method == "POST":
        password = request.form.get("password", "")
        if password:
            analysis = get_password_analysis(password)
    return render_template("index.html", analysis=analysis)

if __name__ == "__main__":
    app.run(debug=True)
