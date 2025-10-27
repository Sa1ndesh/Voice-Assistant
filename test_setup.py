"""
Test Script for Voice Assistant Setup
Run this script to verify that all dependencies are properly installed.
"""

import sys
import importlib

def test_import(module_name, package_name=None):
    """Test if a module can be imported"""
    try:
        importlib.import_module(module_name)
        print(f"✅ {package_name or module_name} - OK")
        return True
    except ImportError as e:
        print(f"❌ {package_name or module_name} - FAILED: {e}")
        return False

def test_microphone():
    """Test microphone access"""
    try:
        import speech_recognition as sr
        r = sr.Recognizer()
        mic_list = sr.Microphone.list_microphone_names()
        print(f"✅ Microphone access - OK ({len(mic_list)} microphones found)")
        return True
    except Exception as e:
        print(f"❌ Microphone access - FAILED: {e}")
        return False

def test_tts():
    """Test text-to-speech"""
    try:
        import pyttsx3
        engine = pyttsx3.init()
        voices = engine.getProperty('voices')
        print(f"✅ Text-to-Speech - OK ({len(voices)} voices available)")
        engine.stop()
        return True
    except Exception as e:
        print(f"❌ Text-to-Speech - FAILED: {e}")
        return False

def main():
    """Main test function"""
    print("🔧 Voice Assistant Setup Test")
    print("=" * 40)
    
    # Test Python version
    python_version = sys.version_info
    if python_version >= (3, 7):
        print(f"✅ Python {python_version.major}.{python_version.minor}.{python_version.micro} - OK")
    else:
        print(f"❌ Python {python_version.major}.{python_version.minor}.{python_version.micro} - Need Python 3.7+")
        return
    
    print("\n📦 Testing Package Imports:")
    
    # Test required packages
    packages = [
        ("speech_recognition", "SpeechRecognition"),
        ("pyttsx3", "pyttsx3"),
        ("datetime", "datetime"),
        ("webbrowser", "webbrowser"),
        ("requests", "requests"),
        ("smtplib", "smtplib"),
        ("sqlite3", "sqlite3"),
        ("tkinter", "tkinter"),
        ("threading", "threading"),
        ("json", "json"),
        ("os", "os")
    ]
    
    failed_imports = []
    for module, name in packages:
        if not test_import(module, name):
            failed_imports.append(name)
    
    print("\n🎤 Testing Hardware Access:")
    
    # Test microphone
    mic_ok = test_microphone()
    
    # Test TTS
    tts_ok = test_tts()
    
    print("\n📊 Test Summary:")
    print("=" * 40)
    
    if failed_imports:
        print(f"❌ Failed imports: {', '.join(failed_imports)}")
        print("💡 Install missing packages with: pip install -r requirements.txt")
    else:
        print("✅ All packages imported successfully")
    
    if not mic_ok:
        print("❌ Microphone access failed")
        print("💡 Check microphone permissions and connections")
    
    if not tts_ok:
        print("❌ Text-to-speech failed")
        print("💡 Try: pip install --upgrade pyttsx3")
    
    if not failed_imports and mic_ok and tts_ok:
        print("\n🎉 All tests passed! Your voice assistant is ready to run.")
        print("🚀 Try running: python main.py")
    else:
        print("\n⚠️  Some tests failed. Please fix the issues above before running the voice assistant.")

if __name__ == "__main__":
    main()
