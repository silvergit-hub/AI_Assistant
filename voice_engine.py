import asyncio
import edge_tts
from playsound import playsound
import os
import soundfile as sf

capricorn_voice_reference = "Voices/capricorn_goodmorning.wav"

audio, sample_rate = sf.read(capricorn_voice_reference)

print("Sample rate:", sample_rate)
print("Duration:", len(audio) / sample_rate, "seconds")
print("Audio shape:", audio.shape)

async def generate_voice(text):
    voice = "en-US-JennyNeural"

    communicate = edge_tts.Communicate(
        text,
        voice,
        rate="24000Hz",
        pitch="-2Hz"
    )

    await communicate.save("Voices/voice.mp3")

def speak(text):
    asyncio.run(generate_voice(text))
    playsound("Voices/voice.mp3")
    os.remove("Voices/voice.mp3")
