import speech_recognition as sr
from googletrans import Translator
from gtts import gTTS
import playsound
import os
import time

# Allowed languages
possible_langs = {
    "en-US": "English",
    "hi-IN": "Hindi",
    "mr-IN": "Marathi",
    "fr-FR": "French",
    "gu-IN": "Gujarati"
}

def listen_and_translate():
    recognizer = sr.Recognizer()
    translator = Translator()

    with sr.Microphone() as source:
        recognizer.adjust_for_ambient_noise(source)
        print("\n🎙️ Speak something... (Ctrl + C to exit)")
        audio = recognizer.listen(source)

    text, detected_lang = None, None

    # Step 1: Try recognition in selected languages
    for lang_code, lang_name in possible_langs.items():
        try:
            text = recognizer.recognize_google(audio, language=lang_code)
            detected_lang = lang_code
            print(f"\n🗣️ Recognized with {lang_name}: {text}")
            break
        except:
            continue

    if not text:
        print("❌ Could not recognize speech in supported languages.")
        return

    try:
        # Step 2: Translate to English
        translated = translator.translate(text, dest="en")

        print(f"🌍 Detected language: {possible_langs.get(detected_lang, 'Unknown')}")
        print(f"🔄 English Translation: {translated.text}")

        # 🎬 Subtitles
        print("\n===== SUBTITLES =====")
        print(f"🗣️ {text}")
        print(f"➡️ {translated.text}")
        print("=====================\n")

        # Step 3: Speak Translation
        tts = gTTS(translated.text, lang="en")
        filename = "output.mp3"
        tts.save(filename)
        playsound.playsound(filename)
        os.remove(filename)

    except Exception as e:
        print("❌ Error:", str(e))


if __name__ == "__main__":
    try:
        while True:
            listen_and_translate()
            time.sleep(1)
    except KeyboardInterrupt:
        print("\n👋 Exiting... Have a great day!")
