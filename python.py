#my first time using git!
#thiis a very simple and easy project just so i know how it works
#ALL CODE IS HANDWRITTEN!!! considering the project size it doesnt seem that much of a brag
import pyautogui
import time
pyautogui.FAILSAFE = True
print("---------------------------")
print("whatsapp and whatnot spammer")
print("go to the top left top right bottom left or bottom right if you wanna stop")
print("---------------------------")
choice = input("what do you wanna spam?")
time.sleep(4)
while True:
    pyautogui.write(choice)
