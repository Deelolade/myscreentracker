import time

from .activity_monitor import get_active_application
from .idle_detector import get_idle_duration

class TrackingEngine:
    def __init__(self, idle_threshold= 10):
        self.idle_threshold = idle_threshold

        self.current_state = None
        self.session_start = None

        self.usage_summary = {}
        self.sessions = []

    def start_session(self, state):
        self.current_state = state
        self.session_start: float = time.monotonic()

        print("SESSION STARTED:", self.current_state)

    def end_session(self):
        if self.current_state is None:
            return

        end_time = time.monotonic()
        duration = end_time - self.session_start

        state_type = self.current_state["type"]
        name = self.current_state["name"]

        key = f"{state_type}:{name}"

        self.usage_summary[key] = (
            self.usage_summary.get(key, 0) + duration
        )

        self.sessions.append({
            "type":state_type,
            "name": name,
            "duration": duration
        })

        self.current_state = None
        self.session_start = None

    def update(self):
        idle_seconds = get_idle_duration()

        if idle_seconds >= self.idle_threshold:
            new_state = {
                    "type": "idle",
                    "name": "Idle",
                }
        else:
            application = get_active_application()

            new_state = {
                "type": "interactive",
                "name": (
                    application["application"]
                    if application
                    else "Unknown"
                    ),
                }

            print("Detected state:", new_state)
            print("Current state:", self.current_state)

            if new_state != self.current_state:
                print("STATE CHANGED")

                self.end_session()
                self.start_session(new_state)

                print("STATE AFTER START:", self.current_state)

    def stop(self):
        self.end_session()


    def get_usage_summary(self):
        summary = self.usage_summary.copy()

        if self.current_state is not None:
            elapsed = time.monotonic() - self.session_start

            key = (
                f"{self.current_state['type']}:"
                f"{self.current_state['name']}"
            )
            summary[key] = summary.get(key, 0) + elapsed

        return summary
