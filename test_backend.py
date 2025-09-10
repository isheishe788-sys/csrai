#!/usr/bin/env python3
"""
Test script to verify backend environment and transcription setup
"""
import os
import sys
from pathlib import Path

# Add the backend directory to Python path
backend_dir = Path(__file__).parent / "app" / "backend"
sys.path.insert(0, str(backend_dir))

# Load environment variables
from dotenv import load_dotenv
load_dotenv(backend_dir / ".env")

print("🔍 Testing Backend Environment Setup")
print("=" * 50)

# Check required environment variables
required_vars = {
    "api_key": "Azure Speech API Key",
    "region": "Azure Speech Region", 
    "AZURE_OPENAI_API_KEY": "Azure OpenAI API Key",
    "AZURE_OPENAI_ENDPOINT": "Azure OpenAI Endpoint",
    "AZURE_OPENAI_REALTIME_DEPLOYMENT": "Azure OpenAI Realtime Deployment"
}

print("\n📋 Environment Variables Check:")
for var, description in required_vars.items():
    value = os.getenv(var)
    if value:
        # Mask the key for security
        masked_value = value[:8] + "..." + value[-4:] if len(value) > 12 else "***"
        print(f"✅ {var}: {masked_value} ({description})")
    else:
        print(f"❌ {var}: NOT SET ({description})")

print("\n🔧 Testing Azure Speech SDK Import:")
try:
    from azure.cognitiveservices.speech import SpeechConfig, SpeechRecognizer
    print("✅ Azure Speech SDK imported successfully")
except ImportError as e:
    print(f"❌ Failed to import Azure Speech SDK: {e}")

print("\n🔧 Testing Speech Configuration:")
try:
    speech_key = os.getenv("api_key")
    service_region = os.getenv("region")
    
    if speech_key and service_region:
        speech_config = SpeechConfig(subscription=speech_key, region=service_region)
        speech_config.speech_recognition_language = "en-US"
        print("✅ Speech configuration created successfully")
    else:
        print("❌ Missing speech configuration variables")
except Exception as e:
    print(f"❌ Failed to create speech configuration: {e}")

print("\n🚀 Backend Test Complete!")
