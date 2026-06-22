from flask import Flask, render_template
from flask_cors import CORS
from routes.events import events_bp
from routes.registrations import registrations_bp

app = Flask(__name__)
CORS(app)

app.register_blueprint(events_bp)
app.register_blueprint(registrations_bp)

@app.route('/')
def index():
    return render_template('index.html')

if __name__ == '__main__':
    app.run(debug=True)