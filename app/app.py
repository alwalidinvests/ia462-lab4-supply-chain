from flask import Flask

app = Flask(_name_)

@app.route("/")
def home():
    return "IA 462 Lab 4 - Supply-Chain-Hardened App"

if _name_ == "_main_":
    app.run(host="0.0.0.0", port=5000)
