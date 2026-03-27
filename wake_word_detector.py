"""
Wake Word Detector - UPDATED VERSION
This program:
1. Runs automatically on startup
2. Stops when voice assistant starts
3. Restarts automatically when voice assistant stops
"""

import speech_recognition as sr
import subprocess
import time
import os
import sys

# Configuration
WAKE_WORD = "hey assistant"  # Change this to your preferred wake word

def listen_for_wake_word():
    """Listen continuously for the wake word"""
    recognizer = sr.Recognizer()
    microphone = sr.Microphone()
    
    print("=" * 50)
    print("Wake Word Detector Started!")
    print(f"Listening for: '{WAKE_WORD}'")
    print("Say the wake word to activate the voice assistant")
    print("=" * 50)
    
    # Adjust for ambient noise once at startup
    with microphone as source:
        print("\nAdjusting for background noise... Please wait")
        recognizer.adjust_for_ambient_noise(source, duration=2)
        print("Ready! Listening...")
    
    while True:
        try:
            with microphone as source:
                # Listen with shorter timeout to save battery
                audio = recognizer.listen(source, timeout=5, phrase_time_limit=3)
            
            try:
                # Recognize speech
                text = recognizer.recognize_google(audio).lower()
                print(f"Heard: {text}")
                
                # Check if wake word is in the recognized text
                if WAKE_WORD in text:
                    print("\n✓ Wake word detected!")
                    print("Starting Voice Assistant...")
                    print("Wake Word Detector will STOP now...")
                    
                    # Start the main voice assistant and WAIT for it to finish
                    # This is the key change - we wait for the assistant to complete
                    result = subprocess.run(['python', 'voice_assistant.py'])
                    
                    # When voice assistant exits, we automatically continue here
                    print("\n" + "=" * 50)
                    print("Voice Assistant has stopped")
                    print("Wake Word Detector is RESTARTING...")
                    print("=" * 50)
                    
                    # Wait a moment before listening again
                    time.sleep(2)
                    
                    # Re-adjust for ambient noise
                    with microphone as source:
                        print("\nRe-adjusting for background noise...")
                        recognizer.adjust_for_ambient_noise(source, duration=1)
                        print("Ready! Listening for wake word again...")
                    
            except sr.UnknownValueError:
                # Could not understand audio - this is normal, just continue
                pass
            except sr.RequestError as e:
                print(f"Could not request results; {e}")
                time.sleep(1)
                
        except sr.WaitTimeoutError:
            # No speech detected - this is normal, just continue
            pass
        except KeyboardInterrupt:
            print("\n\nShutting down wake word detector...")
            break
        except Exception as e:
            print(f"Error: {e}")
            time.sleep(1)

if __name__ == "__main__":
    print("\nStarting Wake Word Detector...")
    print("This program will:")
    print("1. Listen for wake word")
    print("2. Stop when assistant activates")
    print("3. Restart when assistant stops")
    print()
    
    try:
        listen_for_wake_word()
    except KeyboardInterrupt:
        print("\nProgram stopped by user")
    except Exception as e:
        print(f"\nFatal error: {e}")
