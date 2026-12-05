from flask import Flask
app = Flask(_name_)
@app.route("/")
def home():
    return "Welcome to student Management system\n This is a simple flask applicaton"

if (_name_) == "_main_":
    app.run(host="0.0.0.0", port=5500)