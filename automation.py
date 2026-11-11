import pyautogui
import keyboard
import time
import base64
import os
import asyncio

import voice_engine
import ai_engine

image_path = "Screenshots/quiz_screenshot.png"

def KeyListener():
    keyboard.add_hotkey("ctrl+shift+k",ProgramAutomation)
    ExitProgram()

def ProgramAutomation():
    #voice_engine.speak("i am thinking.Wait a minute...")
    screenshot = pyautogui.screenshot()
    screenshot.save("Screenshots/quiz_screenshot.png")
    
    print("Screenshot Captured.")
    
    encoded_image =encode_image(image_path)
    
    
    answer = str(ai_engine.response("",encoded_image))
    #voice_engine.speak(answer)

    os.remove("Screenshots/quiz_screenshot.png")

# Key listener
def ExitProgram():
    while True:
        if keyboard.is_pressed("esc"):
            print("Program ended.")
            break
        time.sleep(0.01)

def encode_image(image_path):
    with open(image_path,"rb")as f:
        return base64.b64encode(f.read()).decode("utf-8")
