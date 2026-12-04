import pyautogui
pyautogui.FAILSAFE = False
pyautogui.PAUSE = 0.5
import time
from datetime import datetime
import pyperclip

print("Open Chrome Browser.....")
pyautogui.hotkey('command', 'space', interval=0.1)
print('Enter Chrome in the search bar and hit enter')
pyautogui.typewrite('chrome', interval=0.5)
pyautogui.press('enter')

print("Launch the website.....")
pyautogui.typewrite('https://www.weather.com', interval=0.5)
pyautogui.press('enter')

print("Hover just LEFT of the 'S' in Santa Clara, slightly above its middle")
time.sleep(5)
start = pyautogui.position()
print("Hover just RIGHT of the degree sign, near the bottom of 52")
time.sleep(5)
end = pyautogui.position()
print("start =", tuple(start), "end =", tuple(end))

# select and copy
pyperclip.copy('')
pyautogui.click(100, end.y)        # click blank space to clear any selection; adjust if needed
time.sleep(0.5)
pyautogui.moveTo(start.x, start.y)
pyautogui.dragTo(end.x, end.y, duration=1, button='left')
time.sleep(0.5)

pyautogui.keyDown('command')
time.sleep(0.2)
pyautogui.press('c')
time.sleep(0.2)
pyautogui.keyUp('command')
time.sleep(0.5)

text = " ".join(pyperclip.paste().split())   # put it on one line
pyperclip.copy(text)                         # ready to paste into one cell
print(text)