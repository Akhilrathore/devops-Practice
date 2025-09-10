from flask import Flask

app=Flask(__name__)

@app.route('/')
def home():

    return "test success"

@app.route('/abt')
def abt():

    return "test abt"


if __name__ == "__main__":
    app.run(debug=True)