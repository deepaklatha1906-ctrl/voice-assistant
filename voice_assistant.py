"""
Voice Assistant - UPDATED VERSION
This program:
1. Starts when wake word is detected
2. Processes your commands
3. Exits cleanly so wake word detector can restart
"""

import speech_recognition as sr
import pyttsx3
import datetime
import webbrowser
import os
import time
import sys

class VoiceAssistant:
    def __init__(self):
        """Initialize the voice assistant"""
        self.recognizer = sr.Recognizer()
        self.microphone = sr.Microphone()
        
        # Initialize text-to-speech engine
        self.engine = pyttsx3.init()
        self.engine.setProperty('rate', 175)  # Speed of speech
        self.engine.setProperty('volume', 0.9)  # Volume (0.0 to 1.0)
        
    def speak(self, text):
        """Convert text to speech"""
        print(f"Assistant: {text}")
        self.engine.say(text)
        self.engine.runAndWait()
    
    def listen(self):
        """Listen to user's command"""
        with self.microphone as source:
            print("\nListening...")
            self.recognizer.adjust_for_ambient_noise(source, duration=0.5)
            
            try:
                audio = self.recognizer.listen(source, timeout=5, phrase_time_limit=5)
                print("Recognizing...")
                
                command = self.recognizer.recognize_google(audio).lower()
                print(f"You said: {command}")
                return command
                
            except sr.WaitTimeoutError:
                self.speak("I didn't hear anything. Please try again.")
                return None
            except sr.UnknownValueError:
                self.speak("Sorry, I didn't understand that.")
                return None
            except sr.RequestError:
                self.speak("Sorry, there's a problem with the speech recognition service.")
                return None
    
    def get_time(self):
        """Tell the current time"""
        now = datetime.datetime.now()
        time_str = now.strftime("%I:%M %p")
        self.speak(f"The time is {time_str}")
    
    def get_date(self):
        """Tell the current date"""
        now = datetime.datetime.now()
        date_str = now.strftime("%B %d, %Y")
        self.speak(f"Today is {date_str}")
    
    def search_web(self, query):
        """Search on Google"""
        search_query = query.replace("search for", "").replace("search", "").strip()
        self.speak(f"Searching for {search_query}")
        webbrowser.open(f"https://www.google.com/search?q={search_query}")
    
    def open_website(self, command):
        """Open common websites"""
        if "youtube" in command:
            self.speak("Opening YouTube")
            webbrowser.open("https://www.youtube.com")
        elif "google" in command:
            self.speak("Opening Google")
            webbrowser.open("https://www.google.com")
        elif "gmail" in command or "email" in command:
            self.speak("Opening Gmail")
            webbrowser.open("https://mail.google.com")
        else:
            self.speak("Sorry, I don't know that website")
    
    def process_command(self, command):
        """Process the user's command"""
        if command is None:
            return True
        
        # Exit commands
        if any(word in command for word in ["exit", "quit", "goodbye", "bye", "stop"]):
            self.speak("Goodbye! Say the wake word to activate me again.")
            return False
        
        # Time
        elif "time" in command:
            self.get_time()
        
        # Date
        elif "date" in command or "today" in command:
            self.get_date()
        
        # Web search
        elif "search" in command:
            self.search_web(command)
        
        # Open website
        elif "open" in command and any(site in command for site in ["youtube", "google", "gmail", "email"]):
            self.open_website(command)
        
        # Introduction
        elif "who are you" in command or "what can you do" in command:
            self.speak("I am your voice assistant. I can tell you the time and date, search the web, and open websites like YouTube and Gmail. Just ask me!")
        
        # Default response
        else:
            self.speak("I'm not sure how to help with that. Try asking me about the time, date, or to search the web.")
        
        return True
    
    def run(self):
        """Main loop for the voice assistant"""
        self.speak("Hello! I am your voice assistant. How can I help you?")
        
        active = True
        command_count = 0
        max_commands = 10  # Auto-exit after 10 commands to save battery
        
        while active and command_count < max_commands:
            command = self.listen()
            active = self.process_command(command)
            command_count += 1
            
            # Small pause between commands
            time.sleep(0.5)
        
        if command_count >= max_commands:
            self.speak("I'm going to sleep now to save battery. Say the wake word to activate me again.")
        
        print("\n" + "=" * 50)
        print("Voice Assistant Exiting...")
        print("Wake Word Detector will restart now")
        print("=" * 50 + "\n")
        
        # Clean exit so wake word detector can restart
        sys.exit(0)

if __name__ == "__main__":
    print("=" * 50)
    print("Voice Assistant Started!")
    print("Wake Word Detector has STOPPED")
    print("=" * 50)
    print()
    
    try:
        assistant = VoiceAssistant()
        assistant.run()
    except KeyboardInterrupt:
        print("\n\nAssistant stopped by user")
        print("Wake Word Detector will restart now\n")
        sys.exit(0)
    except Exception as e:
        print(f"\nError: {e}")
        print("Make sure all required packages are installed")
        print("Wake Word Detector will restart now\n")
        sys.exit(1)
