DHARMA FIR Analysis System
==========================

This project is an AI-powered web application designed to analyze police First Information Reports (FIRs). It processes unstructured FIR text, extracts structured information, and automatically suggests relevant legal sections. The system is built using a Python/Flask backend, Google's Gemini API for AI processing, and Google Firestore for data persistence.

Project Overview
----------------

The core objective of this system is to assist police and legal professionals by rapidly digitizing and analyzing complaint text. It addresses the challenge of processing unstructured, bilingual (e.g., English + Telugu/Hindi) reports by leveraging advanced generative AI.

### Features

*   **AI-Powered Information Extraction:** Parses raw FIR text to extract key entities like complainant details, accused individuals, timestamps, locations, weapons used, and more.
    
*   **Automated Legal Mapping:** Suggests relevant legal sections from acts like the BNS 2023, SC/ST Atrocities Act, and Arms Act based on the offenses described.
    
*   **Structured Data Storage:** Saves all analyzed reports as structured JSON objects in a secure Google Firestore database.
    
*   **Web-Based UI:** Provides a clean, responsive web interface (built with HTML and Tailwind CSS) to submit new FIRs and (in a future update) view past analyses.
    
*   **Bilingual Text Handling:** Capable of understanding and extracting information from mixed-language text.
    

Tech Stack
----------

*   **Backend:** Python 3, Flask
    
*   **AI Model:** Google Gemini (via google-generativeai SDK)
    
*   **Database:** Google Firestore (NoSQL)
    
*   **Frontend:** HTML, Tailwind CSS, JavaScript (Fetch API)
    
*   **Deployment (Environment):** Local Flask development server
    

Setup and Installation
----------------------

Follow these steps to set up and run the project locally.

### 1\. Prerequisites

*   [Python 3.10+](https://www.python.org/downloads/)
    
*   A Google Cloud Project with the **"Generative Language API"** enabled.
    
*   A [Google Gemini API Key](https://ai.google.dev/).
    
*   A Google Firebase project with a **Firestore Database** created.
    

### 2\. Clone the Repository

git clone [https://github.com/guruprashanth2004/dharma-fir-extractor.git](https://github.com/guruprashanth2004/dharma-fir-extractor.git)

cd dharma-fir-extractor

### 3\. Install Python Dependencies

pip install -r requirements.txt

### 4\. Configure Firebase

1.  Go to your [Firebase Project Console](https://console.firebase.google.com/).
    
2.  Navigate to **Project Settings > Service accounts**.
    
3.  Click **"Generate new private key"** and download the JSON file.
    
4.  **Crucial:** Rename this file to serviceAccountKey.json and place it in the root directory of this project.
    

### 5\. Configure Google Gemini API

You must set your Gemini API key as an environment variable.

**On Windows (PowerShell):**

$env:GOOGLE_API_KEY="YOUR_API_KEY"

How to Run the Application
--------------------------

1.  Ensure your environment variable is set (Step 5 above).
    
2.  python app.py
    
3.  Firebase initialized successfully. \* Serving Flask app 'app' \* Debug mode: on \* Running on \[http://127.0.0.1:5000\](http://127.0.0.1:5000)Press CTRL+C to quit
    
4.  Open your web browser and navigate to **http://127.0.0.1:5000**.
    

You can now paste your FIR text into the text area and click "Analyze" to see the results.

Project Note: Approach & Improvements
-------------------------------------

### Approach

The system is designed as a simple three-tier application:

1.  **Frontend (Client):** index.html provides the user interface. It captures the raw FIR text and uses JavaScript's Fetch API to send it to the backend. It then receives the structured JSON response and dynamically renders it on the page.
    
2.  **Backend (Server):** app.py is a Flask server acting as the system's brain.
    
    *   It exposes API endpoints (/analyze-fir, /get-firs) to communicate with the frontend.
        
    *   It handles all business logic, including data validation.
        
    *   It securely communicates with the Firebase and Gemini APIs.
        
3.  **AI & Database (Services):**
    
    *   **Gemini API:** The backend uses a carefully designed prompt (PROMPT\_TEMPLATE) to instruct the Gemini model. This prompt engineering is critical: it forces the model to not only analyze the text but also to return its findings in a specific, parsable JSON format, which includes both the extracted info and the legal mapping.
        
    *   **Firestore:** The resulting JSON is saved as a new document in the firs collection in Firestore, providing a persistent, scalable, and queryable record of all analyses.
        

### Assumptions

*   The user has valid, working credentials for both Google Gemini and Firebase.
    
*   The serviceAccountKey.json file is correctly named and placed in the root directory.
    
*   The GOOGLE\_API\_KEY environment variable is correctly set.
    
*   The input FIR text is reasonably clear. While the model can handle mixed languages and some typos, heavily garbled text may lead to poor extraction.
    

### Possible Improvements

*   **User Authentication:** Implement Firebase Authentication to secure the application, allowing users to log in and only see their own analyzed reports.
    
*   **Advanced UI:** Build a full frontend with React or Angular to create a multi-page dashboard. This could include:
    
    *   A searchable, sortable table of all past FIRs.
        
    *   A dedicated page to view the details of a single FIR.
        
    *   Analytics and visualizations (e.g., charts of common offenses, crime hotspots).
        
*   **Knowledge Base Grounding:** The current legal mapping is based on the model's general knowledge. A significant improvement would be to use the Gemini API's grounding capabilities, pointing it to a specific vector database or document set containing the exact text of the BNS 2023, SC/ST Act, etc., from the provided Google Drive link. This would make the legal mapping far more accurate and defensible.
    
*   **PDF/Image Upload:** Use Optical Character Recognition (OCR) (like Google's Document AI) to allow users to upload scanned PDF or image copies of FIRs, extracting the text automatically before analysis.
    
*   **Production Deployment:** Deploy the application to a production environment like Google Cloud Run (for the backend) and Firebase Hosting (for the frontend) for a scalable, real-world solution.
