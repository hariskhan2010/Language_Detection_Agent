"""
Simple test script for the Language Detection Agent
"""
import requests
import json

BASE_URL = "http://localhost:5000"

def test_language_detection():
    print("Testing Language Detection Agent...")
    
    # Test texts in different languages
    test_texts = [
        "Hello, how are you today?",
        "Bonjour, comment allez-vous?",
        "Hola, ¿cómo estás?",
        "Guten Tag, wie geht es Ihnen?",
        "こんにちは、元気ですか？",
        "Привет, как дела?",
        "你好，你好吗？",
    ]
    
    for text in test_texts:
        print(f"\nTesting text: '{text}'")
        
        # Test language detection
        response = requests.post(
            f"{BASE_URL}/detect",
            headers={"Content-Type": "application/json"},
            data=json.dumps({"text": text})
        )
        
        if response.status_code == 200:
            result = response.json()
            print(f"  Detected language: {result.get('language_name')} ({result.get('primary_language')})")
            print(f"  Confidence: {result.get('confidence_scores', [])[:3]}")  # Show top 3
        else:
            print(f"  Error: {response.json().get('error', 'Unknown error')}")
    
    # Test response generation
    print("\n" + "="*50)
    print("Testing Response Generation...")
    
    for text in test_texts[:3]:  # Test with first 3 texts
        print(f"\nGetting response for: '{text}'")
        
        response = requests.post(
            f"{BASE_URL}/respond",
            headers={"Content-Type": "application/json"},
            data=json.dumps({"text": text})
        )
        
        if response.status_code == 200:
            result = response.json()
            print(f"  Detected language: {result.get('language_name')}")
            print(f"  Response: {result.get('response', 'No response')}")
        else:
            print(f"  Error: {response.json().get('error', 'Unknown error')}")

if __name__ == "__main__":
    test_language_detection()