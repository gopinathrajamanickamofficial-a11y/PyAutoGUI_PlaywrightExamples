import pyautogui
pyautogui.FAILSAFE = False
pyautogui.PAUSE = 0.5
import time
from datetime import datetime
import pyperclip
import pyscreeze

#Step 1: Launch the  Weather website 
print("Open Chrome Browser.....")
pyautogui.hotkey('command', 'space', interval=0.1)
print('Enter Chrome in the search bar and hit enter')
pyautogui.typewrite('chrome', interval=0.5)
pyautogui.press('enter')

print("Launch the website.....")
pyautogui.typewrite('https://www.weather.com', interval=0.5)
pyautogui.press('enter')

#Step 2: Copy the important data from the website
print("Copy the important data from the website.....")

# replace with your own corners
start = (230, 222)            # top-left
end = (525, 318)              # bottom-right

pyperclip.copy('')
pyautogui.moveTo(230, 222)                        # your start point
pyautogui.dragTo(525, 318, duration=1, button='left')   # your end point
time.sleep(0.5)

pyautogui.keyDown('command')
time.sleep(0.2)
pyautogui.press('c')
time.sleep(0.2)
pyautogui.keyUp('command')
time.sleep(0.5)

#Step 3: Open Numbers on Mac
print("Open Numbers on Mac.....")
pyautogui.hotkey('command', 'space', interval=0.1)
print('Enter Numbers in the search bar and hit enter')
pyautogui.typewrite('Numbers', interval=0.5)
pyautogui.press('enter')
pyautogui.hotkey("command", "n", interval=0.1)   # new document
time.sleep(1)  # wait for the new document to open
pyautogui.press("enter")

#Step 4: Create a new row containing three things: today's date & time, copied data and text "Enjoy your day!"
print("Create a new row containing three things: today's date & time, copied data and text 'Enjoy your day!'.....")
#pyautogui.hotkey('command', 'n', interval=0.1)      
pyautogui.typewrite(datetime.now().strftime("%Y-%m-%d %H:%M:%S"), interval=0.5)
pyautogui.press('tab')
pyautogui.hotkey('command', 'v', interval=0.1)
pyautogui.press('tab')
pyautogui.typewrite('Enjoy your day!', interval=0.5)

#Step 5: Save the file with a daily_report_YYYY-MM-DD.numbers format
print("Save the file with a daily_report_YYYY-MM-DD.numbers format.....")
pyautogui.hotkey('command', 's', interval=0.1)
time.sleep(1)
pyautogui.typewrite(f'daily_report_{datetime.now().strftime("%Y-%m-%d")}.numbers', interval=0.5)
pyautogui.press('enter')

#Step 6: Take a screenshot of the entire screen and save it with a daily_report_YYYY-MM-DD.png format
print("Take a screenshot of the entire screen and save it with a daily_report_YYYY-MM-DD.png format.....")
time.sleep(1)
screnshot = pyautogui.screenshot()
screnshot.save(f'daily_report_bot.png')
