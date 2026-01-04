import speech_recognition as sr

def main():
    recognizer = sr.Recognizer()

    # Optional: Adjust for ambient noise (useful for noisy environments)
    with sr.Microphone() as source:
        print("🛠 Calibrating microphone... Please wait...")
        recognizer.adjust_for_ambient_noise(source, duration=2)
        print("🎤 Now speak something...")

        try:
            audio = recognizer.listen(source, timeout=10, phrase_time_limit=15)
            print("🔊 Processing...")

            text = recognizer.recognize_google(audio)
            print("📝 You said:", text)

        except sr.WaitTimeoutError:
            print("⏱ No speech detected (timed out).")
        except sr.UnknownValueError:
            print("❓ Could not understand the audio.")
        except sr.RequestError as e:
            print(f"🚫 Could not request results; {e}")

if __name__ == "__main__":
    main()
