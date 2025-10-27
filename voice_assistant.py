import speech_recognition as sr
import pyttsx3
import datetime
import webbrowser
import os
import random

class VoiceAssistant:
    def __init__(self):
        # Initialize the recognizer and engine
        self.recognizer = sr.Recognizer()
        self.engine = pyttsx3.init()
        self.voice = self.engine.getProperty('voices')
        self.engine.setProperty('voice', self.voice[1].id)  # 0 for male, 1 for female voice
        self.engine.setProperty('rate', 150)  # Speed of speech

    def speak(self, audio):
        """Convert text to speech"""
        print(f"Assistant: {audio}")
        self.engine.say(audio)
        self.engine.runAndWait()

    def listen(self):
        """Listen for audio input and convert to text"""
        with sr.Microphone() as source:
            print("Listening...")
            self.recognizer.pause_threshold = 1
            audio = self.recognizer.listen(source)

        try:
            print("Recognizing...")
            query = self.recognizer.recognize_google(audio, language='en-in')
            print(f"You: {query}\n")
            return query.lower()
        except sr.UnknownValueError:
            self.speak("Sorry, I didn't catch that. Could you please repeat?")
            return ""
        except sr.RequestError:
            self.speak("Sorry, my speech service is down. Please check your internet connection.")
            return ""

    def wish_me(self):
        """Greet the user based on time of day"""
        hour = datetime.datetime.now().hour
        if 0 <= hour < 12:
            self.speak("Good Morning! How can I help you today?")
        elif 12 <= hour < 18:
            self.speak("Good Afternoon! How can I assist you?")
        else:
            self.speak("Good Evening! How may I help you?")

    def process_command(self, command):
        """Process the user's command"""
        if 'time' in command:
            str_time = datetime.datetime.now().strftime("%H:%M")
            self.speak(f"The current time is {str_time}")

        elif 'date' in command or 'day' in command:
            today = datetime.date.today()
            self.speak(f"Today is {today.strftime('%A, %B %d, %Y')}")

        elif 'search' in command or 'google' in command:
            self.speak("What would you like me to search for?")
            search_query = self.listen()
            if search_query:
                url = f"https://www.google.com/search?q={search_query.replace(' ', '+')}"
                webbrowser.open(url)
                self.speak(f"Here are the search results for {search_query}")

        elif 'open youtube' in command:
            webbrowser.open("https://www.youtube.com")
            self.speak("Opening YouTube for you.")

        elif 'thank you' in command or 'thanks' in command:
            responses = ["You're welcome!", "Happy to help!", "Anytime!", "My pleasure!"]
            self.speak(random.choice(responses))

        elif 'exit' in command or 'goodbye' in command or 'bye' in command:
            self.speak("Goodbye! Have a great day!")
            return True

        else:
            self.speak("I'm sorry, I'm not sure how to help with that yet. Could you try something else?")
        
        return False

def main():
    assistant = VoiceAssistant()
    assistant.speak("Initializing your voice assistant...")
    assistant.wish_me()

    while True:
        command = assistant.listen()
        if command:
            should_exit = assistant.process_command(command)
            if should_exit:
                break

if __name__ == "__main__":
    main()
