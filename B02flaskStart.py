from flask import Flask
app = Flask(__name__)

@app.route('/start')
def starting():
    return 'Hello World'

@app.route('/end')
def ending():
    return 'Goodbye World'


if __name__ == '__main__':
    app.run(host="127.0.0.1", port=5000)