import sounddevice as sd

print("🎤 Listing all input devices:")
print(sd.query_devices())

sd.default.device = 1  # Change index based on your mic

duration = 5
print("🎧 Recording for", duration, "seconds...")
recording = sd.rec(int(duration * 44100), samplerate=44100, channels=1)
sd.wait()

print("✅ Done. Microphone captured data.")
