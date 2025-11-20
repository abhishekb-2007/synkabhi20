from flask import Flask, request

app = Flask(__name__)

@app.route("/")
def home():
    name = request.args.get("name", "")
    
    # BAD: Directly embedding user input into HTML
    return f"<h1>Hello {name}</h1>"

app.run(debug=True)
