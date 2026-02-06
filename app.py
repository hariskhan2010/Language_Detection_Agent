"""
Language Detection Agent
A web-based application that detects input language and responds accordingly.
"""

import os
from flask import Flask, render_template, request, jsonify
from langdetect import detect, detect_langs
from google.generativeai import configure, GenerativeModel
import google.generativeai as genai

app = Flask(__name__)

# Configure Gemini API if key is available
GEMINI_API_KEY = os.environ.get('GEMINI_API_KEY')
if GEMINI_API_KEY:
    genai.configure(api_key=GEMINI_API_KEY)
    gemini_model = genai.GenerativeModel('gemini-2.5-flash')
else:
    gemini_model = None


def detect_language(text):
    """
    Detect the language of the input text using multiple methods
    """
    try:
        # Primary detection using langdetect
        detected_lang = detect(text)

        # Get confidence scores for all possible languages
        lang_confidences = detect_langs(text)

        return {
            'primary_language': detected_lang,
            'confidence_scores': [(lang.lang, lang.prob) for lang in lang_confidences],
            'method': 'langdetect'
        }
    except Exception as e:
        # Fallback to Gemini API if available
        if gemini_model:
            try:
                prompt = f"Detect the language of the following text and respond with only the ISO language code: {text[:100]}"
                response = gemini_model.generate_content(prompt)
                detected_lang = response.text.strip()

                return {
                    'primary_language': detected_lang,
                    'confidence_scores': [],
                    'method': 'gemini_api'
                }
            except Exception as gemini_error:
                return {
                    'error': f"Both detection methods failed. Langdetect error: {str(e)}, Gemini error: {str(gemini_error)}"
                }
        else:
            return {
                'error': f"Language detection failed: {str(e)}"
            }


def get_language_info(lang_code):
    """
    Get human-readable language name from language code
    """
    language_names = {
        'en': 'English',
        'ur': 'Urdu',
        'id': 'Indonesian',
        'hi': 'Hindi',
        'ko': 'Korean',
        'es': 'Spanish',
        'de': 'German',
        'it': 'Italian',
        'fr': 'French',
        'sw': 'Swahili',
        'ar': 'Arabic'
    }

    # Handle cases where lang_code might have additional info (like 'en-US')
    base_lang_code = lang_code.split('-')[0].lower() if '-' in lang_code else lang_code.lower()

    return language_names.get(base_lang_code, f"Language ({lang_code})")


@app.route('/')
def index():
    """Main page route"""
    return render_template('index.html')


@app.route('/detect', methods=['POST'])
def detect_language_route():
    """API endpoint for language detection"""
    try:
        data = request.get_json()
        text = data.get('text', '')

        if not text:
            return jsonify({'error': 'No text provided'}), 400

        result = detect_language(text)

        if 'error' in result:
            return jsonify(result), 400

        # Add human-readable language name
        result['language_name'] = get_language_info(result['primary_language'])

        return jsonify(result)

    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/respond', methods=['POST'])
def respond_in_detected_language():
    """API endpoint that responds in the detected language"""
    try:
        data = request.get_json()
        text = data.get('text', '')
        custom_prompt = data.get('prompt', 'Translate this to {language}: {original_text}')

        if not text:
            return jsonify({'error': 'No text provided'}), 400

        # Detect the language of the input text
        detection_result = detect_language(text)

        if 'error' in detection_result:
            return jsonify(detection_result), 400

        detected_lang = detection_result['primary_language']
        # Add human-readable language name if not present
        lang_name = detection_result.get('language_name', get_language_info(detected_lang))

        # Generate a response in the detected language using Gemini if available
        if gemini_model:
            try:
                # Create a prompt that asks Gemini to respond in the detected language
                prompt = f"Respond to this in {lang_name} language: {text}"
                response = gemini_model.generate_content(prompt)

                return jsonify({
                    'detected_language': detected_lang,
                    'language_name': lang_name,
                    'original_text': text,
                    'response': response.text,
                    'method': 'gemini_response'
                })
            except Exception as gemini_error:
                # Fallback to simple response
                return jsonify({
                    'detected_language': detected_lang,
                    'language_name': lang_name,
                    'original_text': text,
                    'response': f"I detected your input as {lang_name}.",
                    'method': 'fallback',
                    'warning': f"Gemini response failed: {str(gemini_error)}"
                })
        else:
            # Simple fallback response
            return jsonify({
                'detected_language': detected_lang,
                'language_name': lang_name,
                'original_text': text,
                'response': f"I detected your input as {lang_name}.",
                'method': 'fallback'
            })

    except Exception as e:
        return jsonify({'error': str(e)}), 500


if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)