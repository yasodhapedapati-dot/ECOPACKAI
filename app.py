from flask import Flask
from dashboard import dashboard_bp

app = Flask(__name__)
app.secret_key = 'ecopackai_secret'
app.register_blueprint(dashboard_bp)

@app.route('/')
def home():
    return "EcoPackAI is running!"

if __name__ == '__main__':
    app.run(debug=True)