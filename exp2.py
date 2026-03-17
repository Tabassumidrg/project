from flask import Flask
app = Flask(__name__)

@app.route('/hello/<name>')
def hello(name):
    return f"Hello, Welcome to GTTC {name}"

#@app.route("/")
#def index():
    #return "Homepage"

#if __name__ == "__main__":
    #app.run(debug=True)