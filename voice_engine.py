import asyncio
import edge_tts
from playsound import playsound
import os

async def generate_voice(text):
    voice = "en-US-JennyNeural"

    communicate = edge_tts.Communicate(
        text,
        voice,
        rate="+10%",
        pitch="-2Hz"
    )

    await communicate.save("Voices/voice.mp3")

def speak(text):
    asyncio.run(generate_voice(text))
    playsound("Voices/voice.mp3")
    os.remove("Voices/voice.mp3")
