import os
import pyttsx3

class FridayVoiceEngine:
    def __init__(self):
        self.tts = pyttsx3.init()
        self._configure_female_voice()

    def _configure_female_voice(self):
        voices = self.tts.getProperty('voices')
        assigned = False
        
        for voice in voices:
            name = voice.name.lower()
            if any(kw in name for kw in ["female", "zira", "hazel", "samantha", "moira"]):
                self.tts.setProperty('voice', voice.id)
                assigned = True
                break
        
        if not assigned and len(voices) > 1:
            self.tts.setProperty('voice', voices[1].id) # Default fallback matching secondary index
            
        self.tts.setProperty('rate', 175)  # Quick, clear cadence
        self.tts.setProperty('volume', 1.0)

    def speak(self, text: str):
        print(f"[Engine Speech] F.R.I.D.A.Y.: {text}")
        self.tts.say(text)
        self.tts.runAndWait()

friday_voice = FridayVoiceEngine()
