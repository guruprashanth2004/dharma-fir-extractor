from flask import Flask, render_template, request, jsonify
from extractor import extract_info
from mapper import map_legal_sections

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/extract', methods=['POST'])
def extract():
    text = request.form['fir_text']
    data = extract_info(text)
    legal = map_legal_sections(data)
    response = {
        "ExtractedData": data,
        "LegalSections": legal
    }
    return jsonify(response)

if __name__ == '__main__':
    app.run(debug=True)
