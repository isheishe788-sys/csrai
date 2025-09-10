#!/usr/bin/env python3
"""
Simple test script to verify the transcription WebSocket endpoint is working.
Run this after starting the backend server.
"""

import asyncio
import websockets
import json
import base64

async def test_transcription_websocket():
    uri = "ws://localhost:8765/transcribe/ws"
    
    print("🧪 Testing transcription WebSocket connection...")
    print(f"Connecting to: {uri}")
    
    try:
        async with websockets.connect(uri) as websocket:
            print("✅ Connected to transcription WebSocket")
            
            # Send a test audio chunk (mock base64 data)
            test_audio = base64.b64encode(b"test audio data").decode('utf-8')
            test_message = {
                "audio_chunk": test_audio
            }
            
            print(f"📤 Sending test message: {json.dumps(test_message)}")
            await websocket.send(json.dumps(test_message))
            
            # Wait for responses
            print("⏳ Waiting for transcription responses...")
            for i in range(5):  # Wait for up to 5 messages
                try:
                    response = await asyncio.wait_for(websocket.recv(), timeout=2.0)
                    data = json.loads(response)
                    print(f"📨 Received response {i+1}: {data}")
                except asyncio.TimeoutError:
                    print(f"⏰ Timeout waiting for message {i+1}")
                    break
                except Exception as e:
                    print(f"❌ Error receiving message {i+1}: {e}")
                    break
            
            print("✅ Test completed successfully!")
            
    except Exception as e:
        print(f"❌ Test failed: {e}")

if __name__ == "__main__":
    asyncio.run(test_transcription_websocket())
