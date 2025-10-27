# 🤖 Voice Assistant - Python Project

A comprehensive voice assistant built in Python that can listen to speech, interpret commands, and perform various tasks through voice interaction. This project demonstrates speech recognition, text-to-speech, API integration, and GUI development.

## 📋 Project Overview

This Voice Assistant project includes three different implementations:
- **Basic Assistant** (`main.py`) - Core functionality with essential commands
- **Advanced Assistant** (`advanced_assistant.py`) - Enhanced features with database, email, and more
- **GUI Assistant** (`gui_assistant.py`) - Visual interface with buttons and chat display

## ✨ Features

### 🟢 Basic Features
- **Speech Recognition** - Convert voice input to text
- **Text-to-Speech** - Respond with natural voice
- **Time & Date** - Get current time and date
- **Web Search** - Search Google for any topic
- **Website Opening** - Open popular websites (YouTube, Google, etc.)
- **Greetings** - Natural conversation starters
- **Error Handling** - Robust error management

### 🔵 Advanced Features
- **Email Integration** - Send emails via voice commands
- **Weather Reports** - Get detailed weather information
- **Database Storage** - SQLite database for reminders and preferences
- **User Preferences** - Remember user name and settings
- **Enhanced Reminders** - Set, view, and manage reminders
- **System Information** - Get computer system details
- **Logging** - Comprehensive activity logging

### 🎨 GUI Features
- **Visual Interface** - Modern dark theme GUI
- **Real-time Chat** - See conversation history
- **Quick Actions** - Instant buttons for common tasks
- **Status Indicators** - Visual listening status
- **Help System** - Built-in help and instructions

## 🛠️ Installation & Setup

### Prerequisites
- Python 3.7 or higher
- Microphone access
- Internet connection (for web features)

### Step 1: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 2: Install Additional System Dependencies

**For Windows:**
```bash
pip install pyaudio
```

**For macOS:**
```bash
brew install portaudio
pip install pyaudio
```

**For Linux (Ubuntu/Debian):**
```bash
sudo apt-get install python3-pyaudio
sudo apt-get install espeak espeak-data libespeak1 libespeak-dev
sudo apt-get install portaudio19-dev
pip install pyaudio
```

### Step 3: Configure API Keys (Optional)

Create a `.env` file in the project root:
```env
WEATHER_API_KEY=your_openweathermap_api_key
EMAIL_ADDRESS=your_email@gmail.com
EMAIL_PASSWORD=your_app_password
OPENAI_API_KEY=your_openai_api_key
```

#### Getting API Keys:

**Weather API (OpenWeatherMap):**
1. Go to [OpenWeatherMap](https://openweathermap.org/api)
2. Sign up for a free account
3. Get your API key from the dashboard

**Email Setup (Gmail):**
1. Enable 2-factor authentication on Gmail
2. Generate an app password: [Google App Passwords](https://support.google.com/accounts/answer/185833)
3. Use the app password in the `.env` file

## 🚀 Usage

### Running the Basic Assistant
```bash
python main.py
```

### Running the Advanced Assistant
```bash
python advanced_assistant.py
```

### Running the GUI Assistant
```bash
python gui_assistant.py
```

## 🗣️ Voice Commands

### Basic Commands
- **"Hello"** - Greet the assistant
- **"What time is it?"** - Get current time
- **"What's the date?"** - Get current date
- **"Search for [topic]"** - Search the web
- **"Open YouTube"** - Open YouTube in browser
- **"Open Google"** - Open Google in browser
- **"Tell me a joke"** - Hear a random joke
- **"Help"** - Get list of available commands
- **"Exit/Quit/Stop"** - Close the assistant

### Advanced Commands
- **"My name is [name]"** - Set your name
- **"What is my name?"** - Get saved name
- **"Send an email"** - Send email via voice
- **"Weather in [city]"** - Get weather report
- **"Detailed weather"** - Get comprehensive weather info
- **"Remind me to [task]"** - Set a reminder
- **"Read my reminders"** - Hear saved reminders
- **"Clear reminders"** - Remove all reminders
- **"System info"** - Get computer information
- **"Calculate [expression]"** - Do basic math

## 📁 Project Structure

```
voice_assistant/
│
├── main.py                 # Basic voice assistant
├── advanced_assistant.py   # Advanced version with more features
├── gui_assistant.py        # GUI version with visual interface
├── config.py              # Configuration and API key management
├── requirements.txt       # Python dependencies
├── README.md             # Project documentation
├── .env                  # Environment variables (create this)
│
├── assistant_data.db     # SQLite database (auto-created)
├── reminders.txt         # Simple reminders file (auto-created)
└── assistant_logs.txt    # Activity logs (auto-created)
```

## 🧠 Technical Implementation

### Core Technologies
- **Speech Recognition**: Google Speech Recognition API
- **Text-to-Speech**: pyttsx3 (offline TTS engine)
- **Web Automation**: pywhatkit, webbrowser
- **Database**: SQLite for data persistence
- **GUI Framework**: tkinter (built-in with Python)
- **API Integration**: requests for HTTP calls

### Architecture
```
Voice Input → Speech Recognition → Command Processing → Action Execution → Voice Response
                                        ↓
                                   Database Storage
                                        ↓
                                   Logging System
```

### Key Classes and Functions

**VoiceAssistant Class:**
- `speak()` - Convert text to speech
- `listen()` - Capture and recognize voice input
- `process_command()` - Parse and execute commands
- `run()` - Main execution loop

**AdvancedVoiceAssistant Class:**
- Extends basic functionality
- Database integration for persistence
- Email and weather features
- Enhanced error handling

**GUIVoiceAssistant Class:**
- Visual interface implementation
- Real-time chat display
- Quick action buttons
- Threading for non-blocking operation

## 🔧 Troubleshooting

### Common Issues

**1. Microphone Not Working:**
```python
# Test microphone access
import speech_recognition as sr
r = sr.Recognizer()
with sr.Microphone() as source:
    print("Say something!")
    audio = r.listen(source)
```

**2. PyAudio Installation Issues:**
- Windows: Download wheel from [PyAudio wheels](https://www.lfd.uci.edu/~gohlke/pythonlibs/#pyaudio)
- macOS: Install with `brew install portaudio`
- Linux: Install system dependencies first

**3. Speech Recognition Errors:**
- Check internet connection
- Ensure microphone permissions
- Reduce background noise
- Speak clearly and at normal pace

**4. Text-to-Speech Not Working:**
- Try different TTS engines
- Check system audio settings
- Install espeak on Linux systems

### Performance Optimization

**Reduce Response Time:**
```python
# Adjust recognition settings
listener.pause_threshold = 0.8  # Faster response
listener.energy_threshold = 300  # Adjust for environment
```

**Improve Accuracy:**
```python
# Calibrate for ambient noise
with microphone as source:
    listener.adjust_for_ambient_noise(source, duration=2)
```

## 🌟 Future Enhancements

### Planned Features
- [ ] **Multi-language Support** - Support for different languages
- [ ] **Smart Home Integration** - Control IoT devices
- [ ] **Calendar Integration** - Manage appointments and events
- [ ] **Music Control** - Play/pause/skip music
- [ ] **File Management** - Voice-controlled file operations
- [ ] **Machine Learning** - Personalized responses
- [ ] **Mobile App** - Android/iOS companion app
- [ ] **Web Interface** - Browser-based control panel

### Advanced Integrations
- **OpenAI GPT** - Natural language conversations
- **Spotify API** - Music streaming control
- **Google Calendar** - Schedule management
- **Home Assistant** - Smart home automation
- **Telegram Bot** - Remote control via messaging

## 📊 Project Metrics

- **Lines of Code**: ~1,500+
- **Features Implemented**: 25+
- **API Integrations**: 4
- **Supported Commands**: 30+
- **Error Handling Cases**: 15+

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/new-feature`)
3. Commit your changes (`git commit -am 'Add new feature'`)
4. Push to the branch (`git push origin feature/new-feature`)
5. Create a Pull Request

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 👨‍💻 Author

**Your Name**
- GitHub: [@yourusername](https://github.com/yourusername)
- Email: your.email@example.com
- LinkedIn: [Your LinkedIn](https://linkedin.com/in/yourprofile)

## 🙏 Acknowledgments

- **Speech Recognition Library** - Google Speech Recognition
- **Text-to-Speech Engine** - pyttsx3 developers
- **OpenWeatherMap** - Weather API service
- **Python Community** - For excellent documentation and support

## 📈 Project Report Summary

This Voice Assistant project demonstrates:

1. **Technical Skills**: Python programming, API integration, GUI development
2. **Problem Solving**: Error handling, user experience design
3. **Software Architecture**: Modular design, database integration
4. **Real-world Application**: Practical voice interface implementation

The project successfully implements both basic and advanced voice assistant features, providing a solid foundation for further development and learning in the field of voice-controlled applications.

---

**Made with ❤️ and Python**
