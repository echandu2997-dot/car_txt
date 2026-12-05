from flask import Flask
app = Flask(__name__)
@app.route("/")
def home():
    return "Welcome to student Management system\n This is a simple flask application"

if (__name__) == "_main_":
    app.run(host="0.0.0.0", port=5500)