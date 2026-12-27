import ctypes
import time
import keyboard

db = 10          # Hány trade-et daráljon le
delay = 0.0054   # A belőtt optimum (5.4 ms)

elso_slot = (670, 350)
increment = 70
trade_slot = (1230, 410)
trade_x, trade_y = trade_slot

user32 = ctypes.windll.user32

# Windows API konstansok
VK_SHIFT = 0x10
KEYEVENTF_KEYUP = 0x0002
MOUSEEVENTF_LEFTDOWN = 0x0002
MOUSEEVENTF_LEFTUP = 0x0004

def precise_sleep(seconds):
    end = time.perf_counter() + seconds
    while time.perf_counter() < end:
        pass

def fast_click(x, y):
    user32.SetCursorPos(x, y)
    user32.mouse_event(MOUSEEVENTF_LEFTDOWN, 0, 0, 0, 0)
    user32.mouse_event(MOUSEEVENTF_LEFTUP, 0, 0, 0, 0)

def run(szam):
    elso_x = elso_slot[0]
    elso_y = elso_slot[1] + ((szam - 1) * increment)

    start = time.perf_counter()
    user32.keybd_event(VK_SHIFT, 0, 0, 0)  # Shift lenyomás
    try:
        for _ in range(db):
            fast_click(elso_x, elso_y)
            precise_sleep(delay)
            fast_click(trade_x, trade_y)
            precise_sleep(delay)
    finally:
        user32.keybd_event(VK_SHIFT, 0, KEYEVENTF_KEYUP, 0)  # Shift garantált felengedés
    elapsed = time.perf_counter() - start
    print(f"[Slot {szam}] Kész! {db} trade: {elapsed:.4f} mp ({elapsed/db*1000:.2f} ms / trade)")

# Alt+1 .. Alt+7 kombók beregisztrálása
for slot_szam in range(1, 8):
    keyboard.add_hotkey(f"alt+{slot_szam}", run, args=(slot_szam,))

print("Fut! Nyomj Alt+1..7-et a trade slotokhoz, vagy Esc-t a kilépéshez.")
keyboard.wait("esc")