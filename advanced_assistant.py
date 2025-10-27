"""
Advanced Voice Assistant with Email, NLP, and Enhanced Features
This version includes email sending, better error handling, and more sophisticated features.
"""

import speech_recognition as sr
import pyttsx3
import datetime
import pywhatkit
import webbrowser
import requests
import smtplib
import os
import threading
import json
import sqlite3
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from config import Config
import logging

# Set up logging
logging.basicConfig(
    filename=Config.LOGS_FILE,
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)

class AdvancedVoiceAssistant:
    def __init__(self):
        """Initialize the advanced voice assistant"""
        self.config = Config()
        self.setup_database()
        
        # Initialize text-to-speech engine
        self.engine = pyttsx3.init()
        self.setup_voice()
        
        # Initialize speech recognizer
        self.listener = sr.Recognizer()
        self.microphone = sr.Microphone()
        
        # Adjust for ambient noise
        with self.microphone as source:
            print("🎤 Adjusting for ambient noise...")
            self.listener.adjust_for_ambient_noise(source, duration=2)
        
        # Assistant state
        self.is_listening = True
        self.user_name = "User"
        
        logging.info("Advanced Voice Assistant initialized")
        print("🤖 Advanced Voice Assistant initialized successfully!")
    
    def setup_database(self):
        """Set up SQLite database for reminders and tasks"""
        try:
            self.conn = sqlite3.connect('assistant_data.db', check_same_thread=False)
            cursor = self.conn.cursor()
            
            # Create reminders table
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS reminders (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    text TEXT NOT NULL,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    due_date TIMESTAMP,
                    completed BOOLEAN DEFAULT FALSE
                )
            ''')
            
            # Create user preferences table
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS preferences (
                    key TEXT PRIMARY KEY,
                    value TEXT NOT NULL
                )
            ''')
            
            self.conn.commit()
            logging.info("Database setup completed")
            
        except Exception as e:
            logging.error(f"Database setup error: {e}")
            print(f"Database setup error: {e}")
    
    def setup_voice(self):
        """Configure the text-to-speech voice settings"""
        voices = self.engine.getProperty('voices')
        
        if len(voices) > 1:
            self.engine.setProperty('voice', voices[1].id)
        else:
            self.engine.setProperty('voice', voices[0].id)
        
        self.engine.setProperty('rate', self.config.SPEECH_RATE)
        self.engine.setProperty('volume', self.config.SPEECH_VOLUME)
    
    def speak(self, text):
        """Convert text to speech with logging"""
        print(f"🤖 {self.config.ASSISTANT_NAME}: {text}")
        logging.info(f"Assistant spoke: {text}")
        self.engine.say(text)
        self.engine.runAndWait()
    
    def listen(self):
        """Enhanced listening with better error handling"""
        try:
            with self.microphone as source:
                print("🎤 Listening...")
                # Adjust for ambient noise periodically
                self.listener.adjust_for_ambient_noise(source, duration=0.5)
                audio = self.listener.listen(
                    source, 
                    timeout=self.config.TIMEOUT, 
                    phrase_time_limit=self.config.PHRASE_TIME_LIMIT
                )
                
            print("🔄 Recognizing...")
            command = self.listener.recognize_google(audio).lower()
            print(f"👤 You said: {command}")
            logging.info(f"User said: {command}")
            return command
            
        except sr.WaitTimeoutError:
            return ""
        except sr.UnknownValueError:
            self.speak("I didn't catch that. Could you please repeat?")
            return ""
        except sr.RequestError as e:
            logging.error(f"Speech recognition error: {e}")
            self.speak("There's an issue with the speech recognition service.")
            return ""
    
    def send_email(self, recipient, subject, body):
        """Send email using SMTP"""
        try:
            if not self.config.EMAIL_ADDRESS or not self.config.EMAIL_PASSWORD:
                self.speak("Email is not configured. Please set up your email credentials in the config file.")
                return False
            
            # Create message
            msg = MIMEMultipart()
            msg['From'] = self.config.EMAIL_ADDRESS
            msg['To'] = recipient
            msg['Subject'] = subject
            
            msg.attach(MIMEText(body, 'plain'))
            
            # Connect to server and send email
            server = smtplib.SMTP(self.config.SMTP_SERVER, self.config.SMTP_PORT)
            server.starttls()
            server.login(self.config.EMAIL_ADDRESS, self.config.EMAIL_PASSWORD)
            
            text = msg.as_string()
            server.sendmail(self.config.EMAIL_ADDRESS, recipient, text)
            server.quit()
            
            self.speak(f"Email sent successfully to {recipient}")
            logging.info(f"Email sent to {recipient}")
            return True
            
        except Exception as e:
            logging.error(f"Email error: {e}")
            self.speak("Sorry, I couldn't send the email. Please check your email configuration.")
            return False
    
    def get_weather_detailed(self, city="London"):
        """Get detailed weather information"""
        try:
            if not self.config.WEATHER_API_KEY:
                self.speak("Weather API key not configured. Please add your OpenWeatherMap API key.")
                return
            
            url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={self.config.WEATHER_API_KEY}&units=metric"
            response = requests.get(url, timeout=10)
            data = response.json()
            
            if response.status_code == 200:
                temp = data['main']['temp']
                feels_like = data['main']['feels_like']
                humidity = data['main']['humidity']
                description = data['weather'][0]['description']
                wind_speed = data['wind']['speed']
                
                weather_report = f"""
                Weather in {city}:
                Temperature: {temp} degrees Celsius, feels like {feels_like} degrees.
                Condition: {description}.
                Humidity: {humidity} percent.
                Wind speed: {wind_speed} meters per second.
                """
                
                self.speak(weather_report)
                logging.info(f"Weather info provided for {city}")
            else:
                self.speak(f"Sorry, I couldn't find weather information for {city}")
                
        except requests.RequestException as e:
            logging.error(f"Weather API error: {e}")
            self.speak("Sorry, there was a network error getting the weather information.")
        except Exception as e:
            logging.error(f"Weather error: {e}")
            self.speak("Sorry, there was an error getting the weather information.")
    
    def add_reminder_to_db(self, text, due_date=None):
        """Add reminder to database"""
        try:
            cursor = self.conn.cursor()
            cursor.execute(
                "INSERT INTO reminders (text, due_date) VALUES (?, ?)",
                (text, due_date)
            )
            self.conn.commit()
            self.speak(f"Reminder added: {text}")
            logging.info(f"Reminder added: {text}")
            
        except Exception as e:
            logging.error(f"Database reminder error: {e}")
            self.speak("Sorry, I couldn't save the reminder.")
    
    def get_reminders_from_db(self):
        """Get reminders from database"""
        try:
            cursor = self.conn.cursor()
            cursor.execute(
                "SELECT text, created_at FROM reminders WHERE completed = FALSE ORDER BY created_at DESC LIMIT 5"
            )
            reminders = cursor.fetchall()
            
            if reminders:
                self.speak("Here are your recent reminders:")
                for text, created_at in reminders:
                    self.speak(f"Reminder: {text}")
            else:
                self.speak("You have no active reminders.")
                
        except Exception as e:
            logging.error(f"Database read error: {e}")
            self.speak("Sorry, I couldn't read your reminders.")
    
    def set_user_preference(self, key, value):
        """Set user preference in database"""
        try:
            cursor = self.conn.cursor()
            cursor.execute(
                "INSERT OR REPLACE INTO preferences (key, value) VALUES (?, ?)",
                (key, value)
            )
            self.conn.commit()
            logging.info(f"Preference set: {key} = {value}")
            
        except Exception as e:
            logging.error(f"Preference error: {e}")
    
    def get_user_preference(self, key, default=None):
        """Get user preference from database"""
        try:
            cursor = self.conn.cursor()
            cursor.execute("SELECT value FROM preferences WHERE key = ?", (key,))
            result = cursor.fetchone()
            return result[0] if result else default
            
        except Exception as e:
            logging.error(f"Preference read error: {e}")
            return default
    
    def process_email_command(self, command):
        """Process email-related commands"""
        if "send email" in command:
            self.speak("Who would you like to send an email to?")
            recipient_command = self.listen()
            
            if recipient_command:
                # Extract email from command (basic implementation)
                if "@" in recipient_command:
                    recipient = recipient_command.strip()
                else:
                    self.speak("Please provide a valid email address.")
                    return
                
                self.speak("What's the subject of the email?")
                subject_command = self.listen()
                
                if subject_command:
                    self.speak("What would you like to say in the email?")
                    body_command = self.listen()
                    
                    if body_command:
                        self.send_email(recipient, subject_command, body_command)
                    else:
                        self.speak("Email cancelled - no message provided.")
                else:
                    self.speak("Email cancelled - no subject provided.")
            else:
                self.speak("Email cancelled - no recipient provided.")
    
    def process_advanced_command(self, command):
        """Process advanced commands"""
        # Set user name
        if "my name is" in command:
            name = command.split("my name is")[-1].strip()
            if name:
                self.user_name = name.title()
                self.set_user_preference("user_name", self.user_name)
                self.speak(f"Nice to meet you, {self.user_name}!")
        
        # Get user name
        elif "what is my name" in command or "who am i" in command:
            saved_name = self.get_user_preference("user_name")
            if saved_name:
                self.user_name = saved_name
                self.speak(f"Your name is {self.user_name}")
            else:
                self.speak("I don't know your name yet. You can tell me by saying 'my name is' followed by your name.")
        
        # Email commands
        elif "email" in command:
            self.process_email_command(command)
        
        # Enhanced weather
        elif "detailed weather" in command or "weather report" in command:
            if "in" in command:
                city = command.split("in")[-1].strip()
                self.get_weather_detailed(city)
            else:
                self.get_weather_detailed()
        
        # System information
        elif "system info" in command or "computer info" in command:
            import platform
            system_info = f"""
            System: {platform.system()}
            Version: {platform.version()}
            Machine: {platform.machine()}
            Processor: {platform.processor()}
            """
            self.speak("Here's your system information:")
            self.speak(system_info)
        
        # Clear reminders
        elif "clear reminders" in command:
            try:
                cursor = self.conn.cursor()
                cursor.execute("UPDATE reminders SET completed = TRUE")
                self.conn.commit()
                self.speak("All reminders have been cleared.")
            except Exception as e:
                logging.error(f"Clear reminders error: {e}")
                self.speak("Sorry, I couldn't clear the reminders.")
        
        else:
            return False  # Command not handled
        
        return True  # Command was handled
    
    def process_command(self, command):
        """Enhanced command processing with advanced features"""
        if not command:
            return True
        
        # Try advanced commands first
        if self.process_advanced_command(command):
            return True
        
        # Basic commands (from original assistant)
        if any(word in command for word in ["hello", "hi", "hey"]):
            greeting = f"Hello{f', {self.user_name}' if self.user_name != 'User' else ''}! How can I help you today?"
            self.speak(greeting)
        
        elif "time" in command:
            current_time = datetime.datetime.now().strftime("%I:%M %p")
            self.speak(f"The current time is {current_time}")
        
        elif "date" in command or "today" in command:
            today = datetime.date.today()
            formatted_date = today.strftime("%B %d, %Y")
            day_name = today.strftime("%A")
            self.speak(f"Today is {day_name}, {formatted_date}")
        
        elif "search" in command:
            search_term = command.replace("search", "").replace("for", "").strip()
            if search_term:
                self.speak(f"Searching for {search_term}")
                pywhatkit.search(search_term)
            else:
                self.speak("What would you like me to search for?")
        
        elif "open" in command:
            site_name = command.replace("open", "").strip()
            sites = {
                "youtube": "https://youtube.com",
                "google": "https://google.com",
                "github": "https://github.com",
                "stackoverflow": "https://stackoverflow.com",
                "wikipedia": "https://wikipedia.org"
            }
            
            for site, url in sites.items():
                if site in site_name.lower():
                    self.speak(f"Opening {site}")
                    webbrowser.open(url)
                    return True
            
            self.speak("Sorry, I don't know that website.")
        
        elif "weather" in command and "detailed" not in command:
            if "in" in command:
                city = command.split("in")[-1].strip()
                self.get_weather_detailed(city)
            else:
                self.get_weather_detailed()
        
        elif "remind me" in command or "set reminder" in command:
            reminder_text = command.replace("remind me", "").replace("set reminder", "").strip()
            if reminder_text:
                self.add_reminder_to_db(reminder_text)
            else:
                self.speak("What would you like me to remind you about?")
        
        elif "my reminders" in command or "read reminders" in command:
            self.get_reminders_from_db()
        
        elif "help" in command or "what can you do" in command:
            help_text = f"""
            Hello{f' {self.user_name}' if self.user_name != 'User' else ''}! I'm your advanced voice assistant. 
            I can help you with: telling time and date, searching the web, opening websites, 
            getting weather information, sending emails, setting and reading reminders, 
            doing calculations, telling jokes, and much more! 
            
            Try saying things like:
            'Send an email', 'What's the weather in New York', 'Set a reminder to call mom', 
            'My name is John', or 'Clear all reminders'.
            """
            self.speak(help_text)
        
        elif any(word in command for word in ["exit", "quit", "stop", "goodbye", "bye"]):
            farewell = f"Goodbye{f', {self.user_name}' if self.user_name != 'User' else ''}! Have a great day!"
            self.speak(farewell)
            return False
        
        else:
            self.speak("I'm not sure how to help with that. You can say 'help' to learn what I can do.")
        
        return True
    
    def run(self):
        """Main loop for the advanced voice assistant"""
        # Load user name if saved
        saved_name = self.get_user_preference("user_name")
        if saved_name:
            self.user_name = saved_name
        
        welcome_message = f"Hello{f', {self.user_name}' if self.user_name != 'User' else ''}! I'm your advanced voice assistant. How can I help you today?"
        self.speak(welcome_message)
        
        while self.is_listening:
            try:
                command = self.listen()
                if not self.process_command(command):
                    break
                    
            except KeyboardInterrupt:
                self.speak("Goodbye!")
                break
            except Exception as e:
                logging.error(f"Unexpected error: {e}")
                self.speak("Sorry, something went wrong. Let me try again.")
        
        # Close database connection
        if hasattr(self, 'conn'):
            self.conn.close()
        
        logging.info("Advanced Voice Assistant session ended")

def main():
    """Main function to start the advanced voice assistant"""
    print("=" * 60)
    print("🤖 ADVANCED VOICE ASSISTANT - PYTHON PROJECT")
    print("=" * 60)
    print("🔧 Initializing advanced features...")
    
    try:
        assistant = AdvancedVoiceAssistant()
        assistant.run()
    except Exception as e:
        print(f"❌ Failed to initialize advanced voice assistant: {e}")
        print("📋 Make sure you have installed all required dependencies:")
        print("pip install -r requirements.txt")
        logging.error(f"Initialization failed: {e}")

if __name__ == "__main__":
    main()
