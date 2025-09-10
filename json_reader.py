from flask import Flask, jsonify
import json

app = Flask(__name__)

@app.route('/api')
def api():
    # Open and read data from the file
    with open('data.json', 'r') as f:
        data = json.load(f)
    return jsonify(data)

@app.route('/')
def home():
    return "<a href='api'>Visit api</a> to get JSON data."

if __name__ == '__main__':
    app.run(debug=True)
