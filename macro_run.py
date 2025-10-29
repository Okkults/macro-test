import pyautogui
import time
import subprocess

# Safety delay so you have time to get ready
time.sleep(3)

# Slight pause after each pyautogui call
pyautogui.PAUSE = 0.05


def activate_app(app_name: str):
    """
    Bring a macOS app to the front using AppleScript.
    Example: "thinkorswim"
    """
    subprocess.call([
        "osascript",
        "-e",
        f'tell application "{app_name}" to activate'
    ])


def move_and_click(x, y, click_type="single", delay_after=0.0):
    """
    Move to (x, y), then click.
    click_type: "single" or "double"
    delay_after: seconds to sleep after
    """
    pyautogui.moveTo(x, y)
    if click_type == "double":
        pyautogui.doubleClick()
    else:
        pyautogui.click()
    if delay_after > 0:
        time.sleep(delay_after)


def move_only(x, y, delay_after=0.0):
    """
    Move mouse to (x, y) with optional pause.
    """
    pyautogui.moveTo(x, y)
    if delay_after > 0:
        time.sleep(delay_after)


def key_press(key, delay_after=0.0):
    """
    Press a single key like 'enter' or 'backspace'.
    """
    pyautogui.press(key)
    if delay_after > 0:
        time.sleep(delay_after)


def type_text(txt, delay_after=0.0):
    """
    Type a string exactly.
    """
    pyautogui.typewrite(txt, interval=0.02)
    if delay_after > 0:
        time.sleep(delay_after)


# --- Bring thinkorswim to front ---
activate_app("thinkorswim")
time.sleep(0.3)

# --- Mouse sequence from your macro header ---
# Click 118,102
move_and_click(118, 102, "single", delay_after=0.05)

# Move to 83,155 then click 72,155
move_only(83, 155, delay_after=0.02)
move_and_click(72, 155, "single", delay_after=0.0)

# Wait 1.222s
time.sleep(1.222)

# --- Keyboard part ---
# backspace, type qqq, enter
key_press('backspace')
type_text('qqq')
key_press('enter')
time.sleep(2.603)

# backspace, type spy, small wait, enter, wait
key_press('backspace')
type_text('spy')
time.sleep(0.513)
key_press('enter')
time.sleep(0.947)

# --- Mouse nav / click chain ---
# Move->click chain exactly like your Macro Recorder list

# 182,248 then click 183,255
move_only(182, 248, delay_after=0.02)
move_and_click(183, 255, "single", delay_after=0.05)

# 323,99 then click 332,104
move_only(323, 99, delay_after=0.02)
move_and_click(332, 104, "single", delay_after=0.05)

# 423,260 then click 427,267
move_only(423, 260, delay_after=0.02)
move_and_click(427, 267, "single", delay_after=0.05)

# 556,91 then click 556,100
move_only(556, 91, delay_after=0.02)
move_and_click(556, 100, "single", delay_after=0.05)

# 875,268 then click 876,275
move_only(875, 268, delay_after=0.02)
move_and_click(876, 275, "single", delay_after=0.05)

# 785,97 then click 789,104
move_only(785, 97, delay_after=0.02)
move_and_click(789, 104, "single", delay_after=0.05)

# 1050,253 then click 1057,251
move_only(1050, 253, delay_after=0.02)
move_and_click(1057, 251, "single", delay_after=0.05)

# Move to bottom dock area 89,1059
move_only(89, 1059, delay_after=0.02)

# spam double clicks at 87,1056 (x3)
move_and_click(87, 1056, "double", delay_after=0.1)
move_and_click(87, 1056, "double", delay_after=0.1)
move_and_click(87, 1056, "double", delay_after=0.1)

# single click same spot
move_and_click(87, 1056, "single", delay_after=0.05)

# small move and click near dock
move_only(80, 1056, delay_after=0.02)
move_and_click(74, 1055, "single", delay_after=0.05)

# final move seen in screenshot
move_only(304, 1047, delay_after=0.02)

print("Macro playback complete.")
