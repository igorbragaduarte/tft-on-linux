import evdev
import os
import sys

try:
    devices = [evdev.InputDevice(path) for path in evdev.list_devices()]
    controller = next((d for d in devices if "Wireless Controller" in d.name or "DualShock 4" in d.name), None)
except PermissionError:
    print("Erro: Execute o script com sudo para ler o controle.")
    sys.exit()

if not controller:
    print("Controle nao encontrado! Verifique o Bluetooth."); exit()

WIDTH, HEIGHT = 1920, 1080
curr_x, curr_y = WIDTH // 2, HEIGHT // 2
sensibilidade = 25

for event in controller.read_loop():
    if event.type == evdev.ecodes.EV_ABS:
        if event.code == evdev.ecodes.ABS_X:
            curr_x = max(0, min(WIDTH, curr_x + ((event.value - 128) / 128) * sensibilidade))
        if event.code == evdev.ecodes.ABS_Y:
            curr_y = max(0, min(HEIGHT, curr_y + ((event.value - 128) / 128) * sensibilidade))
        os.system(f"waydroid shell input mouse move {int(curr_x)} {int(curr_y)}")
    if event.type == evdev.ecodes.EV_KEY:
        if event.code == evdev.ecodes.BTN_SOUTH and event.value == 1:
            os.system(f"waydroid shell input tap {int(curr_x)} {int(curr_y)}")
