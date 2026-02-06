# Language Detection Agent

A web-based application that detects input language and responds accordingly using advanced NLP techniques and Google's Gemini API.

## 🚀 Features

- **Real-time Language Detection**: Accurately identifies the language of input text across 50+ languages
- **Smart Response Generation**: Responds in the detected language using AI
- **Web-based Interface**: Accessible through any modern browser
- **Multi-method Detection**: Combines traditional algorithms with AI for improved accuracy
- **Responsive Design**: Works seamlessly on desktop and mobile devices

## 🛠️ Tech Stack

- **Backend**: Python Flask
- **Frontend**: HTML5, CSS3, JavaScript (ES6+)
- **Language Detection**: `langdetect` library
- **AI Integration**: Google Gemini 2.5 Flash API
- **Styling**: Custom CSS with gradient effects
- **API Communication**: JSON over HTTP

## 📋 Prerequisites

- Python 3.7+
- Google Gemini API Key (optional but recommended for full functionality)

## 🔧 Installation

1. Clone the repository:
```bash
git clone <repository-url>
cd language-detection-agent
```

2. Create a virtual environment (recommended):
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Set up your Google Gemini API key:
```bash
cp .env.example .env
# Edit .env and add your API key
```

## 🚀 Usage

1. Start the application:
```bash
python app.py
```

2. Open your browser and navigate to `http://localhost:5000`

3. Enter text in any language in the input field

4. Click "Detect Language" to identify the language or "Get Response in Detected Language" to get an AI-generated response

## 🏗️ Architecture

```
├── app.py                 # Main Flask application
├── templates/
│   └── index.html         # Main HTML template
├── static/
│   ├── styles.css         # Styling
│   └── script.js          # Client-side JavaScript
├── requirements.txt       # Python dependencies
├── .env.example          # API key configuration example
├── test_app.py           # Test script
├── linkedin_post.txt     # Marketing content
└── README.md             # This file
```

## 🌐 API Endpoints

### POST `/detect`
Detects the language of the provided text.

Request body:
```json
{
  "text": "Your text here..."
}
```

Response:
```json
{
  "primary_language": "en",
  "language_name": "English",
  "confidence_scores": [["en", 0.99], ["de", 0.01]],
  "method": "langdetect"
}
```

### POST `/respond`
Detects the language and generates a response in the same language.

Request body:
```json
{
  "text": "Your text here..."
}
```

Response:
```json
{
  "detected_language": "en",
  "language_name": "English",
  "original_text": "Your text here...",
  "response": "AI-generated response...",
  "method": "gemini_response"
}
```

## 🤖 How It Works

1. **Language Detection**: The system first attempts to detect the language using the `langdetect` library, which implements a Naive Bayes classifier trained on character n-grams.

2. **Confidence Scoring**: Multiple possible languages are returned with confidence probabilities.

3. **AI Enhancement**: If a Google Gemini API key is configured, the system can use Gemini 2.5 Flash for additional language detection or to generate responses in the detected language.

4. **Response Generation**: When requested, the system creates a response in the detected language using the Gemini model.

## 🧪 Testing

Run the test script to verify functionality:
```bash
python test_app.py
```

## 🚀 Deployment

For production deployment:

1. Set environment variables securely
2. Use a production WSGI server like Gunicorn
3. Set up reverse proxy with Nginx
4. Implement proper logging and monitoring

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🐛 Issues

If you encounter any issues, please open an issue on the GitHub repository with detailed information about the problem.

## 🙏 Acknowledgments

- [langdetect](https://github.com/Mimino666/langdetect) for the language detection capabilities
- [Google Gemini](https://deepmind.google/technologies/gemini/) for the AI enhancement features
- [Flask](https://flask.palletsprojects.com/) for the web framework