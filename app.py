import os
import json
from flask import Flask, request, jsonify, render_template
from flask_cors import CORS
import google.generativeai as genai
import firebase_admin
from firebase_admin import credentials, firestore

# --- CONFIGURATION ---

# Initialize Flask App
app = Flask(__name__, template_folder='.')
CORS(app) # Enable Cross-Origin Resource Sharing

# Configure Gemini API
try:
    api_key = os.environ.get("GOOGLE_API_KEY")
    if not api_key:
        raise ValueError("GOOGLE_API_KEY environment variable not set.")
    genai.configure(api_key=api_key)
except ValueError as e:
    print(f"Error: {e}")
    exit()

# Configure Firebase
try:
    cred = credentials.Certificate("serviceAccountKey.json")
    firebase_admin.initialize_app(cred)
    db = firestore.client()
    print("Firebase initialized successfully.")
except Exception as e:
    print(f"Error initializing Firebase: {e}")
    print("Please ensure 'serviceAccountKey.json' is present and valid.")
    db = None

# --- GEMINI PROMPT ENGINEERING ---
PROMPT_TEMPLATE = """
As an expert AI/ML legal assistant for the DHARMA project, your task is to analyze the following police First Information Report (FIR) text. The text may be a mix of English and another language.

Your primary objectives are:
1.  **Extract Structured Information:** Meticulously extract key entities and details from the text and structure them into a JSON object.
2.  **Perform Legal Mapping:** Based on the extracted offenses, identify and list the relevant sections from the Indian Penal Code (or its equivalent like BNS 2023), SC/ST Atrocities Act, Arms Act, and any other relevant laws.

**Input FIR Text:**
---
{fir_text}
---

**Instructions:**
1.  Read the FIR text carefully, paying attention to names, dates, places, actions, and descriptions.
2.  The output MUST be a single, valid JSON object. Do not include any text or formatting before or after the JSON object.
3.  The JSON object must follow the exact structure specified below. If a piece of information is not available in the text, use `null` or an empty array `[]` for the corresponding field.
4.  For the "Impact" field, summarize the emotional, social, and physical consequences described in the report.
5.  For "LegalMapping", provide the act, the section number, and a brief description of why it's relevant.

**Required JSON Output Structure:**
```json
{{
  "ExtractedInfo": {{
    "Complainant": {{
      "Name": "string",
      "Father": "string",
      "Age": "integer",
      "Community": "string",
      "Occupation": "string",
      "Address": "string"
    }},
    "DateTime": "string",
    "Place": "string",
    "Accused": [
      {{
        "Name": "string",
        "Age": "integer",
        "Relation": "string",
        "History": "string",
        "Occupation": "string",
        "Address": "string",
        "Description": "string"
      }}
    ],
    "Vehicles": ["string"],
    "WeaponsUsed": ["string"],
    "Offences": ["string"],
    "Injuries": "string",
    "PropertyLoss": ["string"],
    "Threats": ["string"],
    "Witnesses": ["string"],
    "Impact": "string",
    "Summary": "string"
  }},
  "LegalMapping": [
    {{
      "Act": "string",
      "Section": "string",
      "Description": "string"
    }}
  ]
}}
```
"""

# --- FLASK API ROUTES ---

@app.route('/')
def index():
    """Renders the main HTML page."""
    return render_template('index.html')

@app.route('/analyze-fir', methods=['POST'])
def analyze_fir():
    """
    API endpoint to analyze FIR text.
    It takes raw text, sends it to Gemini, gets structured data,
    and saves it to Firestore.
    """
    if not request.json or 'fir_text' not in request.json:
        return jsonify({"error": "Invalid request. 'fir_text' is required."}), 400

    fir_text = request.json['fir_text']
    if not fir_text.strip():
        return jsonify({"error": "FIR text cannot be empty."}), 400

    response_text = "" 
    try:
        # --- Call Gemini API ---
        model = genai.GenerativeModel('models/gemini-2.5-flash-preview-09-2025') # <-- UPDATED MODEL
        prompt = PROMPT_TEMPLATE.format(fir_text=fir_text)
        
        print("Sending request to Gemini with model 'models/gemini-2.5-flash-preview-09-2025'...")
        response = model.generate_content(prompt)

        print("Raw response from Gemini:", response.text) 
        
        json_start = response.text.find('{')
        json_end = response.text.rfind('}')
        
        if json_start == -1 or json_end == -1:
            print("Error: Could not find a valid JSON object in the Gemini response.")
            raise ValueError("Could not find a valid JSON object in the Gemini response.")
            
        response_text = response.text[json_start:json_end+1]
        
        print("Cleaned response text for parsing:", response_text) 
        
        analysis_result = json.loads(response_text)
        
        print("Successfully parsed JSON from Gemini.") 

        # --- Save to Firestore ---
        if db:
            try:
                # Create a new document in the 'firs' collection
                fir_ref = db.collection('firs').document()
                analysis_result['id'] = fir_ref.id
                fir_ref.set(analysis_result)
                print(f"Successfully saved FIR analysis to Firestore with ID: {fir_ref.id}")
            except Exception as e:
                print(f"Error saving to Firestore: {e}")
                analysis_result['database_error'] = str(e)
        else:
            print("Firestore not initialized. Skipping database save.")
            analysis_result['id'] = 'db_not_connected'


        return jsonify(analysis_result)

    except json.JSONDecodeError as json_err:
        print("Error: Failed to decode JSON from Gemini response.")
        print("Raw response was:", response.text)
        print("Cleaned text was:", response_text)
        print(f"JSONDecodeError: {json_err}")
        return jsonify({
            "error": "Failed to parse the analysis from the AI model. The model may have returned an unexpected format."
        }), 500
    except Exception as e:
        print(f"An unexpected error occurred: {e}")
        import traceback 
        traceback.print_exc() 
        return jsonify({"error": f"An internal server error occurred: {str(e)}"}), 500

@app.route('/get-firs', methods=['GET'])
def get_firs():
    """API endpoint to retrieve all analyzed FIRs from Firestore."""
    if not db:
        return jsonify({"error": "Database not connected."}), 500
        
    try:
        firs_ref = db.collection('firs').stream()
        firs_list = [doc.to_dict() for doc in firs_ref]
        return jsonify(firs_list)
    except Exception as e:
        print(f"Error fetching from Firestore: {e}")
        return jsonify({"error": "Could not retrieve FIRs from the database."}), 500


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)




