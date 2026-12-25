import time

from .activity_monitor import get_active_application
from .idle_detector import get_idle_duration

def monitor():
    print("Screen monitoring initiated....")

    while True:
        idle_seconds = get_idle_duration()
        application = get_active_application()

        if idle_seconds >= 10:
            status = "IDLE"
            application_name = None
        else:
            status = "ACTIVE"
            application_name = (
                application["application"]
                if application
                else "Unknown"
            )

        print({
        "status": status,
        "application": application_name,
        "idle_seconds":round(idle_seconds, 1)
        })

        time.sleep(2)
