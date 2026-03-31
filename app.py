from flask import Flask

app = Flask(__name__)

@app.route('/')
def home():
    return """
    <h1>Student Result Management System</h1>
    <p>Manage and view student results easily.</p>
    """

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
