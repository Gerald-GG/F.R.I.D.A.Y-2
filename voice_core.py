import os
import sys
import json
import queue
import pyttsx3
import requests  # 👈 Added for live backend transmission
import sounddevice as sd
from vosk import Model, KaldiRecognizer

# Thread-safe container queue for hardware raw sound stream buffer bytes
audio_queue = queue.Queue()

# Endpoint for your running F.R.I.D.A.Y-2 backend instance
BACKEND_URL = "http://localhost:5000/api/command" # Adjust port if your backend runs elsewhere

def init_tts():
    """Initializes and builds the system speech synthesizer engine properties."""
    engine = pyttsx3.init()
    engine.setProperty('rate', 185)  
    engine.setProperty('volume', 1.0) 
    
    voices = engine.getProperty('voices')
    for voice in voices:
        if "english" in voice.name.lower() or "en" in voice.languages:
            engine.setProperty('voice', voice.id)
            break
    return engine

def speak(text, engine):
    """Outputs text strings via raw system speech out channels cleanly."""
    print(f"\n[FRIDAY-TTS]: {text}")
    engine.say(text)
    engine.runAndWait()

def send_to_backend(command_text, tts_engine):
    """Transmits the processed voice text directly to the active interface pipeline."""
    try:
        print(f"[*] Transmitting data payload: '{command_text}' -> {BACKEND_URL}")
        response = requests.post(
            BACKEND_URL, 
            json={"command": command_text, "sender": "user"},
            timeout=3
        )
        if response.status_code == 200:
            # If the backend sends a specific text response back, let FRIDAY say it!
            data = response.json()
            if "reply" in data:
                speak(data["reply"], tts_engine)
        else:
            print(f"[!] Backend rejected transmission: Status {response.status_code}")
    except requests.exceptions.RequestException:
        print("[!] Network breakdown: Cannot reach backend server. Is it running?")

def audio_stream_callback(indata, frames, time, status):
    """Callback execution loop to push audio data straight into processing queue."""
    if status:
        print(status, file=sys.stderr)
    audio_queue.put(bytes(indata))

def run_voice_core():
    if not os.path.exists("model"):
        print("[ERROR]: Localized 'model' directory missing!")
        sys.exit(1)

    print("\n[*] Spinning up F.R.I.D.A.Y. Vocal Synthesis Arrays...")
    tts_engine = init_tts()
    
    speak("Voice routing matrices are live. Standing by for oral commands.", tts_engine)

    vosk_model = Model("model")
    device_info = sd.query_devices(None, 'input')
    sample_rate = int(device_info['default_samplerate'])
    
    recognizer = KaldiRecognizer(vosk_model, sample_rate)

    with sd.RawInputStream(samplerate=sample_rate, blocksize=8000, dtype='int16', channels=1, callback=audio_stream_callback):
        while True:
            data = audio_queue.get()
            if recognizer.AcceptWaveform(data):
                result_json = json.loads(recognizer.Result())
                spoken_text = result_json.get("text", "").strip()
                
                if spoken_text:
                    print(f"\n[USER SPOKE]: {spoken_text}")
                    
                    # Core keyword router logic
                    if "friday" in spoken_text or "system" in spoken_text or "status" in spoken_text:
                        # Send it straight into the frontend/backend ecosystem!
                        send_to_backend(spoken_text, tts_engine)
                        
                    elif "terminate sequence" in spoken_text or "shut down" in spoken_text:
                        speak("Disengaging voice recognition systems. Standby.", tts_engine)
                        break

if __name__ == "__main__":
    try:
        run_voice_core()
    except KeyboardInterrupt:
        print("\n[!] Vocal interaction subsystem suspended gracefully.")
