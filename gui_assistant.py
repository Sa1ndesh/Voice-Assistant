"""
GUI Voice Assistant using Tkinter
A visual interface for the voice assistant with buttons and text display.
"""

import tkinter as tk
from tkinter import ttk, scrolledtext, messagebox
import threading
import speech_recognition as sr
import pyttsx3
import datetime
import webbrowser
import pywhatkit
from main import VoiceAssistant

class GUIVoiceAssistant:
    def __init__(self, root):
        self.root = root
        self.root.title("🤖 Voice Assistant - Python Project")
        self.root.geometry("800x600")
        self.root.configure(bg='#2c3e50')
        
        # Initialize voice assistant
        self.assistant = VoiceAssistant()
        self.is_listening = False
        
        self.setup_gui()
        
    def setup_gui(self):
        """Set up the GUI interface"""
        # Main frame
        main_frame = tk.Frame(self.root, bg='#2c3e50')
        main_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        # Title
        title_label = tk.Label(
            main_frame, 
            text="🤖 Voice Assistant", 
            font=('Arial', 24, 'bold'),
            fg='#ecf0f1',
            bg='#2c3e50'
        )
        title_label.pack(pady=(0, 20))
        
        # Status frame
        status_frame = tk.Frame(main_frame, bg='#2c3e50')
        status_frame.pack(fill=tk.X, pady=(0, 20))
        
        self.status_label = tk.Label(
            status_frame,
            text="🔴 Ready to listen",
            font=('Arial', 14),
            fg='#e74c3c',
            bg='#2c3e50'
        )
        self.status_label.pack()
        
        # Control buttons frame
        button_frame = tk.Frame(main_frame, bg='#2c3e50')
        button_frame.pack(fill=tk.X, pady=(0, 20))
        
        # Listen button
        self.listen_button = tk.Button(
            button_frame,
            text="🎤 Start Listening",
            command=self.toggle_listening,
            font=('Arial', 12, 'bold'),
            bg='#27ae60',
            fg='white',
            relief=tk.FLAT,
            padx=20,
            pady=10
        )
        self.listen_button.pack(side=tk.LEFT, padx=(0, 10))
        
        # Clear button
        clear_button = tk.Button(
            button_frame,
            text="🗑️ Clear Chat",
            command=self.clear_chat,
            font=('Arial', 12),
            bg='#e67e22',
            fg='white',
            relief=tk.FLAT,
            padx=20,
            pady=10
        )
        clear_button.pack(side=tk.LEFT, padx=(0, 10))
        
        # Help button
        help_button = tk.Button(
            button_frame,
            text="❓ Help",
            command=self.show_help,
            font=('Arial', 12),
            bg='#3498db',
            fg='white',
            relief=tk.FLAT,
            padx=20,
            pady=10
        )
        help_button.pack(side=tk.LEFT)
        
        # Chat display
        chat_frame = tk.Frame(main_frame, bg='#2c3e50')
        chat_frame.pack(fill=tk.BOTH, expand=True, pady=(0, 20))
        
        tk.Label(
            chat_frame,
            text="💬 Conversation",
            font=('Arial', 14, 'bold'),
            fg='#ecf0f1',
            bg='#2c3e50'
        ).pack(anchor=tk.W)
        
        self.chat_display = scrolledtext.ScrolledText(
            chat_frame,
            wrap=tk.WORD,
            width=70,
            height=15,
            font=('Arial', 11),
            bg='#34495e',
            fg='#ecf0f1',
            insertbackground='#ecf0f1',
            relief=tk.FLAT,
            padx=10,
            pady=10
        )
        self.chat_display.pack(fill=tk.BOTH, expand=True)
        
        # Quick action buttons
        quick_frame = tk.Frame(main_frame, bg='#2c3e50')
        quick_frame.pack(fill=tk.X)
        
        tk.Label(
            quick_frame,
            text="⚡ Quick Actions",
            font=('Arial', 12, 'bold'),
            fg='#ecf0f1',
            bg='#2c3e50'
        ).pack(anchor=tk.W, pady=(0, 10))
        
        # Quick action buttons grid
        quick_buttons_frame = tk.Frame(quick_frame, bg='#2c3e50')
        quick_buttons_frame.pack(fill=tk.X)
        
        quick_actions = [
            ("🕐 Time", self.get_time),
            ("📅 Date", self.get_date),
            ("🌤️ Weather", self.get_weather),
            ("🔍 Search", self.search_web),
            ("📺 YouTube", lambda: self.open_website("youtube")),
            ("🌐 Google", lambda: self.open_website("google"))
        ]
        
        for i, (text, command) in enumerate(quick_actions):
            btn = tk.Button(
                quick_buttons_frame,
                text=text,
                command=command,
                font=('Arial', 10),
                bg='#7f8c8d',
                fg='white',
                relief=tk.FLAT,
                padx=15,
                pady=5
            )
            btn.grid(row=i//3, column=i%3, padx=5, pady=5, sticky='ew')
        
        # Configure grid weights
        for i in range(3):
            quick_buttons_frame.columnconfigure(i, weight=1)
        
        # Add welcome message
        self.add_to_chat("🤖 Assistant", "Hello! I'm your voice assistant. Click 'Start Listening' or use the quick action buttons to get started!")
    
    def add_to_chat(self, sender, message):
        """Add message to chat display"""
        self.chat_display.insert(tk.END, f"{sender}: {message}\n\n")
        self.chat_display.see(tk.END)
    
    def toggle_listening(self):
        """Toggle listening state"""
        if not self.is_listening:
            self.start_listening()
        else:
            self.stop_listening()
    
    def start_listening(self):
        """Start listening for voice commands"""
        self.is_listening = True
        self.listen_button.config(text="🛑 Stop Listening", bg='#e74c3c')
        self.status_label.config(text="🟢 Listening...", fg='#27ae60')
        
        # Start listening in a separate thread
        threading.Thread(target=self.listen_loop, daemon=True).start()
    
    def stop_listening(self):
        """Stop listening for voice commands"""
        self.is_listening = False
        self.listen_button.config(text="🎤 Start Listening", bg='#27ae60')
        self.status_label.config(text="🔴 Ready to listen", fg='#e74c3c')
    
    def listen_loop(self):
        """Main listening loop"""
        while self.is_listening:
            try:
                command = self.assistant.listen()
                if command and self.is_listening:
                    self.root.after(0, self.add_to_chat, "👤 You", command)
                    
                    # Process command
                    response = self.process_command(command)
                    if response:
                        self.root.after(0, self.add_to_chat, "🤖 Assistant", response)
                    
                    # Check if should stop
                    if any(word in command for word in ["exit", "quit", "stop", "goodbye", "bye"]):
                        self.root.after(0, self.stop_listening)
                        break
                        
            except Exception as e:
                print(f"Listening error: {e}")
                break
    
    def process_command(self, command):
        """Process voice command and return response"""
        try:
            if "time" in command:
                current_time = datetime.datetime.now().strftime("%I:%M %p")
                response = f"The current time is {current_time}"
                self.assistant.speak(response)
                return response
            
            elif "date" in command:
                today = datetime.date.today()
                formatted_date = today.strftime("%B %d, %Y")
                day_name = today.strftime("%A")
                response = f"Today is {day_name}, {formatted_date}"
                self.assistant.speak(response)
                return response
            
            elif "search" in command:
                search_term = command.replace("search", "").replace("for", "").strip()
                if search_term:
                    response = f"Searching for {search_term}"
                    self.assistant.speak(response)
                    pywhatkit.search(search_term)
                    return response
                else:
                    response = "What would you like me to search for?"
                    self.assistant.speak(response)
                    return response
            
            elif "open" in command:
                if "youtube" in command:
                    webbrowser.open("https://youtube.com")
                    response = "Opening YouTube"
                elif "google" in command:
                    webbrowser.open("https://google.com")
                    response = "Opening Google"
                else:
                    response = "I can open YouTube or Google for you"
                
                self.assistant.speak(response)
                return response
            
            elif "weather" in command:
                response = "I would need a weather API key to get weather information. You can set this up in the config file."
                self.assistant.speak(response)
                return response
            
            elif any(word in command for word in ["hello", "hi", "hey"]):
                response = "Hello! How can I help you today?"
                self.assistant.speak(response)
                return response
            
            elif "help" in command:
                self.show_help()
                return "Showing help information"
            
            else:
                response = "I'm not sure how to help with that. Try asking for time, date, search, or opening websites."
                self.assistant.speak(response)
                return response
                
        except Exception as e:
            print(f"Command processing error: {e}")
            return "Sorry, there was an error processing your command."
    
    def get_time(self):
        """Get current time"""
        current_time = datetime.datetime.now().strftime("%I:%M %p")
        response = f"The current time is {current_time}"
        self.assistant.speak(response)
        self.add_to_chat("🤖 Assistant", response)
    
    def get_date(self):
        """Get current date"""
        today = datetime.date.today()
        formatted_date = today.strftime("%B %d, %Y")
        day_name = today.strftime("%A")
        response = f"Today is {day_name}, {formatted_date}"
        self.assistant.speak(response)
        self.add_to_chat("🤖 Assistant", response)
    
    def get_weather(self):
        """Get weather (placeholder)"""
        response = "Weather feature requires API setup. Please configure your OpenWeatherMap API key in the config file."
        self.assistant.speak(response)
        self.add_to_chat("🤖 Assistant", response)
    
    def search_web(self):
        """Prompt for web search"""
        search_term = tk.simpledialog.askstring("Web Search", "What would you like to search for?")
        if search_term:
            response = f"Searching for {search_term}"
            self.assistant.speak(response)
            self.add_to_chat("🤖 Assistant", response)
            pywhatkit.search(search_term)
    
    def open_website(self, site):
        """Open website"""
        sites = {
            "youtube": "https://youtube.com",
            "google": "https://google.com"
        }
        
        if site in sites:
            webbrowser.open(sites[site])
            response = f"Opening {site.title()}"
            self.assistant.speak(response)
            self.add_to_chat("🤖 Assistant", response)
    
    def clear_chat(self):
        """Clear chat display"""
        self.chat_display.delete(1.0, tk.END)
        self.add_to_chat("🤖 Assistant", "Chat cleared! How can I help you?")
    
    def show_help(self):
        """Show help dialog"""
        help_text = """
🤖 Voice Assistant Help

Voice Commands:
• "What time is it?" - Get current time
• "What's the date?" - Get current date  
• "Search for [topic]" - Search the web
• "Open YouTube/Google" - Open websites
• "Hello" - Greet the assistant
• "Exit/Quit/Stop" - Stop listening

Quick Actions:
Use the buttons below the chat for instant actions.

Tips:
• Speak clearly and wait for the microphone icon
• Use the Start/Stop Listening button to control voice input
• Quick action buttons work without voice commands
        """
        
        messagebox.showinfo("Help - Voice Assistant", help_text)

def main():
    """Main function to start the GUI voice assistant"""
    try:
        import tkinter.simpledialog
        
        root = tk.Tk()
        app = GUIVoiceAssistant(root)
        root.mainloop()
        
    except ImportError as e:
        print(f"Import error: {e}")
        print("Please install required packages: pip install -r requirements.txt")
    except Exception as e:
        print(f"Error starting GUI: {e}")

if __name__ == "__main__":
    main()
