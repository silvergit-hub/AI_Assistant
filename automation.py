import pyautogui

answers = {
    "A":(500,600),
    "B":(1400,600),
    "C":(500,1000),
    "D":(1400,1000)
}

correct_answer = input("Variant: ")


x,y = answers[correct_answer]

pyautogui.moveTo(x,y,duration=0.1)