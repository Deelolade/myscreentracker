import ctypes
from ctypes import wintypes

class LASTINPUTINFO(ctypes.Structure):
    _fields_ = [
        ("cbSize",  wintypes.UINT),
        ("dwTime", wintypes.DWORD)
    ]

def get_idle_duration() -> float:
    """
        Return seconds since the last keyboard or mouse input.
        """
    last_input = LASTINPUTINFO()

    last_input.cbSize = ctypes.sizeof(LASTINPUTINFO)

    success = ctypes.windll.user32.GetLastInputInfo(
        ctypes.byref(last_input)
    )

    if not success:
        raise ctypes.WinError()

    current_tick = ctypes.windll.kernel32.GetTickCount()

    elapsed = (current_tick - last_input.dwTime) & 0xFFFFFFFF

    return elapsed / 1000.0


def is_idle(threshold: int = 60) -> bool:
       """
       Return True if inactivity reaches the threshold.
       """
       return get_idle_duration() >= threshold
