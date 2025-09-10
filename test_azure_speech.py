#!/usr/bin/env python3
"""
Test script to verify Azure Speech SDK integration
"""
import os
import sys
from pathlib import Path
from dotenv import load_dotenv

# Add the backend directory to the path
backend_dir = Path(__file__).parent / "app" / "backend"
sys.path.insert(0, str(backend_dir))

# Load environment variables
load_dotenv(backend_dir / ".env")

def test_azure_speech_import():
    """Test if Azure Speech SDK can be imported"""
    try:
        import azure.cognitiveservices.speech as speechsdk
        print("✅ Azure Speech SDK imported successfully")
        return True
    except ImportError as e:
        print(f"❌ Failed to import Azure Speech SDK: {e}")
        return False

def test_environment_variables():
    """Test if required environment variables are set"""
    api_key = os.getenv("api_key")
    region = os.getenv("region")
    
    if not api_key:
        print("❌ api_key environment variable not set")
        return False
    if not region:
        print("❌ region environment variable not set")
        return False
    
    print(f"✅ Environment variables found - API Key: {api_key[:8]}..., Region: {region}")
    return True

def test_speech_config():
    """Test if SpeechConfig can be created"""
    try:
        import azure.cognitiveservices.speech as speechsdk
        
        api_key = os.getenv("api_key")
        region = os.getenv("region")
        
        if not api_key or not region:
            print("❌ Missing required environment variables")
            return False
        
        speech_config = speechsdk.SpeechConfig(subscription=api_key, region=region)
        speech_config.speech_recognition_language = "en-US"
        
        print("✅ SpeechConfig created successfully")
        return True
    except Exception as e:
        print(f"❌ Failed to create SpeechConfig: {e}")
        return False

def main():
    """Run all tests"""
    print("🧪 Testing Azure Speech SDK Integration")
    print("=" * 50)
    
    tests = [
        test_azure_speech_import,
        test_environment_variables,
        test_speech_config
    ]
    
    passed = 0
    total = len(tests)
    
    for test in tests:
        if test():
            passed += 1
        print()
    
    print("=" * 50)
    print(f"Tests passed: {passed}/{total}")
    
    if passed == total:
        print("🎉 All tests passed! Azure Speech SDK is ready to use.")
        return 0
    else:
        print("❌ Some tests failed. Please check the configuration.")
        return 1

if __name__ == "__main__":
    sys.exit(main())
