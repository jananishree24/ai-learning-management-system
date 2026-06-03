import os
from flask import Flask, request, jsonify, render_template
from main import TestAnalyzer

# Ensure the app points to the correct relative templates and static folders
app = Flask(__name__, 
            template_folder='templates',
            static_folder='static')

analyzer = TestAnalyzer("dummy-key")

@app.route('/')
def index():
    print("Serving index.html from templates/")
    return render_template('index.html')

# Add common 404 redirects
@app.route('/index')
def redirect_index():
    return render_template('index.html')

@app.route('/dashboard')
def dashboard():
    return render_template('index.html')

@app.route('/analyze', methods=['POST'])
def analyze():
    data = request.json
    score = data.get("score")
    subject = data.get("subject")

    result = analyzer._local_analysis(score, subject)
    return jsonify(result)

if __name__ == '__main__':
    app.run(debug=True)