from gtts import gTTS
import os
from pathlib import Path
from datetime import datetime
from deep_translator import GoogleTranslator

def convert_text_to_speech(string, lang):
    string = GoogleTranslator(source='auto', target=lang).translate(string)
    tts = gTTS(text=string, lang=lang)
    project_root = Path(__file__).resolve().parent.parent
    file_path = project_root / "speechFiles"
    os.makedirs(file_path, exist_ok=True)
    timestamp = datetime.now().strftime("%Y%m%d%H%M%S")  # unique timestamp based on system time
    tts.save(file_path / f"speech_{lang}_{timestamp}.mp3")
    os.startfile(file_path / f"speech_{lang}_{timestamp}.mp3")

if __name__ == "__main__":
    try:
        print("#####-Enter a Text to convert it to speech-#####")
        string = input(" ")
        print("What language do you want?")
        print("For English, enter 'en';\nFor Spanish, enter 'es'; \nFor French, enter 'fr'; \nFor Hindi, enter 'hi'")
        lang = input("ENTER VALUE: ")
        convert_text_to_speech(string, lang)
    except:
        print("Your audio is saved in the '\\speechFiles' folder. Try playing the saved audio file.")