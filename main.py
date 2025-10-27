"""
Voice Assistant - Python Project
A comprehensive voice assistant that can perform various tasks through voice commands.
Features: Speech recognition, text-to-speech, web search, time/date, weather, and more.
"""

import speech_recognition as sr
import pyttsx3
import datetime
import pywhatkit
import webbrowser
import requests
import smtplib
import os
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
import threading
import json

class VoiceAssistant:
    def __init__(self):
        # Initialize text-to-speech engine
        self.engine = pyttsx3.init()
        self.setup_voice()
        
        # Initialize speech recognizer
        self.listener = sr.Recognizer()
        self.microphone = sr.Microphone()
        
        # Adjust for ambient noise
        with self.microphone as source:
            print("Adjusting for ambient noise...")
            self.listener.adjust_for_ambient_noise(source, duration=1)
        
        # Assistant settings
        self.assistant_name = "Assistant"
        self.user_name = "User"
        
        print("Voice Assistant initialized successfully!")
    
    def setup_voice(self):
        """Configure the text-to-speech voice settings"""
        voices = self.engine.getProperty('voices')
        
        # Set voice (try to use female voice if available)
        if len(voices) > 1:
            self.engine.setProperty('voice', voices[1].id)  # Female voice
        else:
            self.engine.setProperty('voice', voices[0].id)  # Default voice
        
        # Set speech rate and volume
        self.engine.setProperty('rate', 180)  # Speed of speech
        self.engine.setProperty('volume', 0.9)  # Volume level (0.0 to 1.0)
    
    def speak(self, text):
        """Convert text to speech"""
        print(f"{self.assistant_name}: {text}")
        self.engine.say(text)
        self.engine.runAndWait()
    
    def listen(self):
        """Listen for voice input and convert to text"""
        try:
            with self.microphone as source:
                print("Listening...")
                # Listen for audio with timeout
                audio = self.listener.listen(source, timeout=5, phrase_time_limit=10)
                
            print("Recognizing...")
            # Use Google's speech recognition
            command = self.listener.recognize_google(audio).lower()
            print(f"You said: {command}")
            return command
            
        except sr.WaitTimeoutError:
            print("Listening timeout")
            return ""
        except sr.UnknownValueError:
            print("Could not understand audio")
            self.speak("Sorry, I didn't catch that. Could you please repeat?")
            return ""
        except sr.RequestError as e:
            print(f"Error with speech recognition service: {e}")
            self.speak("Sorry, there's an issue with the speech recognition service.")
            return ""
    
    def get_current_time(self):
        """Get and speak current time"""
        current_time = datetime.datetime.now().strftime("%I:%M %p")
        response = f"The current time is {current_time}"
        self.speak(response)
    
    def get_current_date(self):
        """Get and speak current date"""
        today = datetime.date.today()
        formatted_date = today.strftime("%B %d, %Y")
        day_name = today.strftime("%A")
        response = f"Today is {day_name}, {formatted_date}"
        self.speak(response)
    
    def search_web(self, query):
        """Search the web using pywhatkit"""
        try:
            search_term = query.replace("search", "").replace("for", "").strip()
            if search_term:
                self.speak(f"Searching for {search_term}")
                pywhatkit.search(search_term)
            else:
                self.speak("What would you like me to search for?")
        except Exception as e:
            print(f"Search error: {e}")
            self.speak("Sorry, I couldn't perform the search right now.")
    
    def open_website(self, site_name):
        """Open popular websites"""
        sites = {
            "youtube": "https://youtube.com",
            "google": "https://google.com",
            "github": "https://github.com",
            "stackoverflow": "https://stackoverflow.com",
            "wikipedia": "https://wikipedia.org",
            "facebook": "https://facebook.com",
            "twitter": "https://twitter.com",
            "instagram": "https://instagram.com",
            "linkedin": "https://linkedin.com"
        }
        
        for site, url in sites.items():
            if site in site_name.lower():
                self.speak(f"Opening {site}")
                webbrowser.open(url)
                return
        
        self.speak("Sorry, I don't know that website.")
    
    def get_weather(self, city="London"):
        """Get weather information (requires API key)"""
        try:
            # You'll need to get a free API key from OpenWeatherMap
            api_key = os.getenv("WEATHER_API_KEY")
            if not api_key:
                self.speak("Weather API key not configured. Please add your OpenWeatherMap API key to the config.")
                return
            
            url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"
            response = requests.get(url)
            data = response.json()
            
            if response.status_code == 200:
                temp = data['main']['temp']
                description = data['weather'][0]['description']
                self.speak(f"The weather in {city} is {description} with a temperature of {temp} degrees Celsius")
            else:
                self.speak("Sorry, I couldn't get the weather information right now.")
                
        except Exception as e:
            print(f"Weather error: {e}")
            self.speak("Sorry, there was an error getting the weather information.")
    
    def tell_joke(self):
        """Tell a random joke"""
        jokes = [
            "Why don't scientists trust atoms? Because they make up everything!",
            "Why did the scarecrow win an award? He was outstanding in his field!",
            "Why don't eggs tell jokes? They'd crack each other up!",
            "What do you call a fake noodle? An impasta!",
            "Why did the math book look so sad? Because it had too many problems!"
        ]
        
        import random
        joke = random.choice(jokes)
        self.speak(joke)
    
    def set_reminder(self, reminder_text):
        """Set a simple reminder (basic implementation)"""
        try:
            # Save reminder to a simple text file
            timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            with open("reminders.txt", "a") as file:
                file.write(f"{timestamp}: {reminder_text}\n")
            
            self.speak(f"Reminder set: {reminder_text}")
        except Exception as e:
            print(f"Reminder error: {e}")
            self.speak("Sorry, I couldn't set the reminder.")
    
    def read_reminders(self):
        """Read saved reminders"""
        try:
            if os.path.exists("reminders.txt"):
                with open("reminders.txt", "r") as file:
                    reminders = file.readlines()
                
                if reminders:
                    self.speak("Here are your reminders:")
                    for reminder in reminders[-5:]:  # Read last 5 reminders
                        self.speak(reminder.strip())
                else:
                    self.speak("You have no reminders.")
            else:
                self.speak("You have no reminders.")
        except Exception as e:
            print(f"Read reminders error: {e}")
            self.speak("Sorry, I couldn't read your reminders.")
    
    def calculate(self, expression):
        """Perform basic calculations"""
        try:
            # Remove "calculate" from the expression
            math_expr = expression.replace("calculate", "").replace("what is", "").strip()
            
            # Basic safety check - only allow numbers and basic operators
            allowed_chars = "0123456789+-*/.() "
            if all(c in allowed_chars for c in math_expr):
                result = eval(math_expr)
                self.speak(f"The answer is {result}")
            else:
                self.speak("Sorry, I can only do basic math calculations.")
                
        except Exception as e:
            print(f"Calculation error: {e}")
            self.speak("Sorry, I couldn't calculate that.")
    
    def process_command(self, command):
        """Process voice commands and execute appropriate actions"""
        if not command:
            return True
        
        # Greeting commands
        if any(word in command for word in ["hello", "hi", "hey"]):
            self.speak("Hello! How can I help you today?")
        
        # Time and date commands
        elif "time" in command:
            self.get_current_time()
        
        elif "date" in command or "today" in command:
            self.get_current_date()
        
        # Search commands
        elif "search" in command:
            self.search_web(command)
        
        # Website opening commands
        elif "open" in command:
            site_name = command.replace("open", "").strip()
            self.open_website(site_name)
        
        # Weather commands
        elif "weather" in command:
            if "in" in command:
                city = command.split("in")[-1].strip()
                self.get_weather(city)
            else:
                self.get_weather()
        
        # Joke commands
        elif "joke" in command or "funny" in command:
            self.tell_joke()
        
        # Reminder commands
        elif "remind me" in command or "set reminder" in command:
            reminder_text = command.replace("remind me", "").replace("set reminder", "").strip()
            if reminder_text:
                self.set_reminder(reminder_text)
            else:
                self.speak("What would you like me to remind you about?")
        
        elif "my reminders" in command or "read reminders" in command:
            self.read_reminders()
        
        # Calculation commands
        elif any(word in command for word in ["calculate", "what is", "plus", "minus", "multiply", "divide"]):
            self.calculate(command)
        
        # Assistant info
        elif "who are you" in command or "what are you" in command:
            self.speak("I am your voice assistant, created to help you with various tasks through voice commands.")
        
        # Help command
        elif "help" in command or "what can you do" in command:
            help_text = """I can help you with many things! You can ask me to:
            Tell you the time or date,
            Search the web,
            Open websites like YouTube or Google,
            Get weather information,
            Tell jokes,
            Set reminders,
            Do basic calculations,
            And much more! Just speak naturally and I'll try to help."""
            self.speak(help_text)
        
        # Exit commands
        elif any(word in command for word in ["exit", "quit", "stop", "goodbye", "bye"]):
            self.speak("Goodbye! Have a great day!")
            return False
        
        # Unknown command
        else:
            self.speak("I'm not sure how to help with that. You can say 'help' to learn what I can do.")
        
        return True
    
    def run(self):
        """Main loop to run the voice assistant"""
        self.speak("Hello! I am your voice assistant. How can I help you today?")
        
        while True:
            try:
                command = self.listen()
                if not self.process_command(command):
                    break
                    
            except KeyboardInterrupt:
                self.speak("Goodbye!")
                break
            except Exception as e:
                print(f"Unexpected error: {e}")
                self.speak("Sorry, something went wrong. Let me try again.")

def main():
    """Main function to start the voice assistant"""
    print("=" * 50)
    print("🎤 VOICE ASSISTANT - PYTHON PROJECT")
    print("=" * 50)
    print("Initializing...")
    
    try:
        assistant = VoiceAssistant()
        assistant.run()
    except Exception as e:
        print(f"Failed to initialize voice assistant: {e}")
        print("Make sure you have installed all required dependencies:")
        print("pip install -r requirements.txt")

if __name__ == "__main__":
    main()
