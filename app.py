from flask import Flask

app = Flask(__name__)

@app.route('/')
def home():
    return '<h1>Hello from lCl0udl\'s Flask project!</h1>'

@app.route('/greet/<name>')
def greet(name):
    return f'<h2>Hello {name}!</h2>'

@app.route('/convert/<celsius>')
def convert(celsius):
    try:
        f = float(celsius) * 9/5 + 32
        return f'<h2>{celsius}°C = {f:.1f}°F</h2>'
    except:
        return '<h2>Invalid number</h2>'

if __name__ == '__main__':
    app.run(debug=True)
