import os
from flask import Flask, render_template, jsonify
from flask_cors import CORS
from data import species_data, users

app = Flask(__name__, template_folder='templates', static_folder='static')
CORS(app)  # Allow cross-origin requests; restrict in production

app.secret_key = os.environ.get('FLASK_SECRET', 'change-this-secret-in-production')

@app.route('/')
def index():
    # Keep index for testing if you want to serve full site from Render.
    return render_template('index.html')

@app.route('/api/species')
def list_species():
    # Return the whole species data as JSON
    return jsonify(species_data)

@app.route('/api/species/<scientific_name>')
def get_species(scientific_name):
    if scientific_name in species_data:
        return jsonify(species_data[scientific_name])
    else:
        return jsonify({"error": "Species not found"}), 404

@app.route('/health')
def health():
    return jsonify({"status": "ok"})

if __name__ == '__main__':
    # For local testing only. Render will use gunicorn with the start command.
    app.run(debug=True, host='0.0.0.0', port=int(os.environ.get('PORT', 5000)))
