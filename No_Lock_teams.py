import ctypes
import time
import pyautogui

ES_CONTINUOUS       = 0x80000000
ES_SYSTEM_REQUIRED  = 0x00000001
ES_DISPLAY_REQUIRED = 0x00000002
FLAGS = ES_CONTINUOUS | ES_SYSTEM_REQUIRED | ES_DISPLAY_REQUIRED
set_state = ctypes.windll.kernel32.SetThreadExecutionState

print("Mantendo PC acordado e status verde no Teams. Ctrl+C para sair.")

try:
    while True:        
        set_state(FLAGS)
        
        x, y = pyautogui.position()
        pyautogui.moveTo(x+1, y)
        pyautogui.moveTo(x, y)

        time.sleep(180)

except KeyboardInterrupt:
    set_state(ES_CONTINUOUS)
    print("\nScript encerrado.")
