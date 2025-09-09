import ctypes, time, signal, sys

ES_CONTINUOUS       = 0x80000000
ES_SYSTEM_REQUIRED  = 0x00000001
ES_DISPLAY_REQUIRED = 0x00000002
FLAGS = ES_CONTINUOUS | ES_SYSTEM_REQUIRED | ES_DISPLAY_REQUIRED

set_state = ctypes.windll.kernel32.SetThreadExecutionState

print("Mantendo o PC acordado. Ctrl+C para sair.")
try:
    while True:
        set_state(FLAGS)
        time.sleep(180)
except KeyboardInterrupt:
    # Restaura estado padrão
    set_state(ES_CONTINUOUS)
    sys.exit(0)
