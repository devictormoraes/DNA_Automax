import time
import pyautogui as pa
import pyperclip

time.sleep(5)
x, y = pa.position()
pyperclip.copy(f"pa.click(x={str(x)}, y={str(y)})")
pa.alert("Posição copiada!")