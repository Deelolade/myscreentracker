import win32gui
import win32process
import psutil

def get_active_application():
    # Get the currently active window
    hwnd = win32gui.GetForegroundWindow()
    # return none if no active window
    if not hwnd:
        return None
    # get window title
    window_title = win32gui.GetWindowText(hwnd)

    # Get process id associated with the window
    _, process_id = win32process.GetWindowThreadProcessId(hwnd)

    try:
        process = psutil.Process(process_id)

        return{
            "process_id": process_id,
            "application": process.name(),
            "window_title": window_title,
        }
    except (psutil.NoSuchProcess, psutil.AccessDenied):
        return None



# What have we accomplished?
# Our function now:
# 1. Retrieves the active window.
# 2. Retrieves its title.
# 3. Identifies the process associated with that window.
# 4. Retrieves the process name.
# 5. Returns the information as a Python dictionary.
    