import json
import keyboard
import time
import random
import subprocess
import string
import win32api
from wonderwords import RandomWord, RandomSentence

with open('my_rhythm.json', 'r') as f:
    RHYTHM_TIMINGS = json.load(f)


r = RandomWord()
s = RandomSentence()

# --- CONFIGURATION ---
# How long to HOLD the key down (so Bongo Cat sees it)
KEY_HOLD_TIME = 0.05 

# Speed between letters (lower is faster)
# TYPING_SPEED = 0.1 

def open_notepad():
    """Opens Notepad and waits for it to appear."""
    print("Opening Notepad...")
    subprocess.Popen(['notepad.exe'])
    time.sleep(2)

def is_interrupted():
    """
    Checks if the user is interfering (Mouse/Modifiers).
    Returns True if we should pause.
    """
    if (win32api.GetAsyncKeyState(0x10) < 0 or  # Shift
        win32api.GetAsyncKeyState(0x11) < 0 or  # Ctrl
        win32api.GetAsyncKeyState(0x12) < 0 or  # Alt
        win32api.GetAsyncKeyState(0x01) < 0 or  # Left Click
        win32api.GetAsyncKeyState(0x02) < 0):   # Right Click
        return True
    return False

def type_sentence():
    """Generates a random sentence and types it."""
    sentence = s.sentence() + " "
    rhythm_index = 0
    
    for char in sentence:
        if keyboard.is_pressed('esc'):
            print("Stopping...")
            return False
        
        while is_interrupted():
            time.sleep(0.05)

        if char.isupper() or char in "!@#$%^&*()_+{}|:\"<>?":
            keyboard.write(char)
            time.sleep(KEY_HOLD_TIME)
        else:
            keyboard.press(char)
            time.sleep(KEY_HOLD_TIME)
            keyboard.release(char)
        
        rhythm_index = (rhythm_index + 1) % len(RHYTHM_TIMINGS)
        time.sleep(RHYTHM_TIMINGS[rhythm_index])

    return True

# --- MAIN LOOP ---
print("--- Bongo Cat Word Typer ---")
print("1. Press F8 to Open Notepad and Start.")
print("2. Press ESC to Stop.")

while True:
    keyboard.wait('f8')
    
    open_notepad()
    
    print("Typing started... (Press ESC to stop)")
    
    while True:
        if keyboard.is_pressed('esc'):
            print("Exiting typing mode...")
            break
            
        keep_going = type_sentence()
        if not keep_going:
            break
            
    time.sleep(1)
    print("Ready. Press F8 to start again.")