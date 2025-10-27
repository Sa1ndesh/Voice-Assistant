"""
Configuration file for Voice Assistant
Store API keys and settings here
"""

import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

class Config:
    """Configuration class for the voice assistant"""
    
    # API Keys (get these from respective services)
    WEATHER_API_KEY = os.getenv("WEATHER_API_KEY", "")  # OpenWeatherMap API key
    OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "")   # OpenAI API key for advanced NLP
    
    # Email Configuration (for sending emails)
    EMAIL_ADDRESS = os.getenv("EMAIL_ADDRESS", "")
    EMAIL_PASSWORD = os.getenv("EMAIL_PASSWORD", "")   # Use app password for Gmail
    SMTP_SERVER = os.getenv("SMTP_SERVER", "smtp.gmail.com")
    SMTP_PORT = int(os.getenv("SMTP_PORT", "587"))
    
    # Voice Assistant Settings
    ASSISTANT_NAME = "Assistant"
    SPEECH_RATE = 180  # Words per minute
    SPEECH_VOLUME = 0.9  # Volume level (0.0 to 1.0)
    
    # Speech Recognition Settings
    TIMEOUT = 5  # Seconds to wait for speech
    PHRASE_TIME_LIMIT = 10  # Maximum seconds for a phrase
    
    # File Paths
    REMINDERS_FILE = "reminders.txt"
    LOGS_FILE = "assistant_logs.txt"

# Instructions for setting up API keys
API_SETUP_INSTRUCTIONS = """
🔑 API Setup Instructions:

1. Weather API (OpenWeatherMap):
   - Go to https://openweathermap.org/api
   - Sign up for a free account
   - Get your API key
   - Add WEATHER_API_KEY=your_key_here to .env file

2. Email Configuration (Gmail):
   - Enable 2-factor authentication on your Gmail account
   - Generate an app password: https://support.google.com/accounts/answer/185833
   - Add EMAIL_ADDRESS=your_email@gmail.com to .env file
   - Add EMAIL_PASSWORD=your_app_password to .env file

3. OpenAI API (Optional - for advanced NLP):
   - Go to https://platform.openai.com/api-keys
   - Create an account and get API key
   - Add OPENAI_API_KEY=your_key_here to .env file

Create a .env file in the project root with your keys:
WEATHER_API_KEY=your_weather_api_key
EMAIL_ADDRESS=your_email@gmail.com
EMAIL_PASSWORD=your_app_password
OPENAI_API_KEY=your_openai_key
"""

def print_setup_instructions():
    """Print API setup instructions"""
    print(API_SETUP_INSTRUCTIONS)

if __name__ == "__main__":
    print_setup_instructions()
