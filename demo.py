"""
Voice Assistant Demo Script
Demonstrates the capabilities of the voice assistant with automated examples.
"""

import time
import datetime
from main import VoiceAssistant

class VoiceAssistantDemo:
    def __init__(self):
        """Initialize the demo"""
        self.assistant = VoiceAssistant()
        
    def demo_text_to_speech(self):
        """Demonstrate text-to-speech capabilities"""
        print("\n🗣️  TEXT-TO-SPEECH DEMO")
        print("=" * 40)
        
        demo_phrases = [
            "Hello! Welcome to the Voice Assistant demo.",
            "I can speak in a natural voice using text-to-speech technology.",
            "Let me show you what I can do!"
        ]
        
        for phrase in demo_phrases:
            print(f"Speaking: {phrase}")
            self.assistant.speak(phrase)
            time.sleep(1)
    
    def demo_time_date(self):
        """Demonstrate time and date functions"""
        print("\n🕐 TIME & DATE DEMO")
        print("=" * 40)
        
        self.assistant.speak("Let me tell you the current time and date.")
        
        # Current time
        current_time = datetime.datetime.now().strftime("%I:%M %p")
        time_message = f"The current time is {current_time}"
        print(f"Time: {time_message}")
        self.assistant.speak(time_message)
        
        time.sleep(1)
        
        # Current date
        today = datetime.date.today()
        formatted_date = today.strftime("%B %d, %Y")
        day_name = today.strftime("%A")
        date_message = f"Today is {day_name}, {formatted_date}"
        print(f"Date: {date_message}")
        self.assistant.speak(date_message)
    
    def demo_calculations(self):
        """Demonstrate calculation capabilities"""
        print("\n🧮 CALCULATION DEMO")
        print("=" * 40)
        
        calculations = [
            ("10 + 5", "15"),
            ("20 * 3", "60"),
            ("100 / 4", "25.0"),
            ("2 ** 8", "256")
        ]
        
        self.assistant.speak("I can perform basic calculations. Here are some examples:")
        
        for expression, expected in calculations:
            try:
                result = eval(expression)
                message = f"{expression} equals {result}"
                print(f"Calculation: {message}")
                self.assistant.speak(message)
                time.sleep(1)
            except:
                print(f"Error calculating: {expression}")
    
    def demo_jokes(self):
        """Demonstrate joke telling"""
        print("\n😄 JOKE DEMO")
        print("=" * 40)
        
        jokes = [
            "Why don't scientists trust atoms? Because they make up everything!",
            "Why did the scarecrow win an award? He was outstanding in his field!",
            "What do you call a fake noodle? An impasta!"
        ]
        
        self.assistant.speak("I can also tell jokes to brighten your day!")
        
        for joke in jokes:
            print(f"Joke: {joke}")
            self.assistant.speak(joke)
            time.sleep(2)
    
    def demo_features_overview(self):
        """Give an overview of all features"""
        print("\n🌟 FEATURES OVERVIEW")
        print("=" * 40)
        
        features = [
            "Voice recognition to understand your speech",
            "Natural text-to-speech responses",
            "Time and date information",
            "Web search capabilities",
            "Website opening commands",
            "Basic calculations",
            "Joke telling for entertainment",
            "Weather reports with API integration",
            "Email sending functionality",
            "Reminder management system",
            "And much more!"
        ]
        
        self.assistant.speak("Here's what I can do for you:")
        
        for i, feature in enumerate(features, 1):
            print(f"{i}. {feature}")
            if i <= 5:  # Speak first 5 features
                self.assistant.speak(feature)
                time.sleep(0.5)
    
    def run_full_demo(self):
        """Run the complete demo"""
        print("🤖 VOICE ASSISTANT DEMONSTRATION")
        print("=" * 50)
        print("This demo will showcase the voice assistant capabilities")
        print("without requiring voice input.")
        print("=" * 50)
        
        # Introduction
        self.assistant.speak("Welcome to the Voice Assistant demonstration!")
        time.sleep(1)
        
        # Run individual demos
        self.demo_text_to_speech()
        time.sleep(2)
        
        self.demo_time_date()
        time.sleep(2)
        
        self.demo_calculations()
        time.sleep(2)
        
        self.demo_jokes()
        time.sleep(2)
        
        self.demo_features_overview()
        time.sleep(1)
        
        # Conclusion
        print("\n🎉 DEMO COMPLETE")
        print("=" * 40)
        self.assistant.speak("Thank you for watching the demonstration! To use the voice assistant with real voice commands, run the main script and start speaking!")
        
        print("\nTo try the voice assistant:")
        print("• Basic version: python main.py")
        print("• Advanced version: python advanced_assistant.py") 
        print("• GUI version: python gui_assistant.py")

def main():
    """Main function to run the demo"""
    try:
        demo = VoiceAssistantDemo()
        
        print("Choose demo mode:")
        print("1. Full automated demo")
        print("2. Text-to-speech only")
        print("3. Features overview")
        
        choice = input("\nEnter your choice (1-3) or press Enter for full demo: ").strip()
        
        if choice == "2":
            demo.demo_text_to_speech()
        elif choice == "3":
            demo.demo_features_overview()
        else:
            demo.run_full_demo()
            
    except KeyboardInterrupt:
        print("\n\nDemo interrupted by user.")
    except Exception as e:
        print(f"\nDemo error: {e}")
        print("Make sure all dependencies are installed: pip install -r requirements.txt")

if __name__ == "__main__":
    main()
