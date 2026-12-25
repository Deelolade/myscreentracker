# import time
# from src.myscreentracker.core.activity_monitor import get_active_application


# def main():
#     print("MyScreenTracker started...")

#     while True:
#         application = get_active_application()

#         if application:
#             print(application)

#         time.sleep(2)


# if __name__ == "__main__":
#     main()
#

# import time

# from myscreentracker.core.idle_detector import (
#     get_idle_duration,
#     is_idle,
# )


# def main():
#     print("MyScreenTracker Idle Monitor Started...")

#     while True:
#         idle_seconds = get_idle_duration()

#         status = "IDLE" if is_idle(30) else "ACTIVE"

#         print(
#             f"Idle time: {idle_seconds:.1f}s | "
#             f"Status: {status}"
#         )

#         time.sleep(2)


# if __name__ == "__main__":
#     main()


# from src.myscreentracker.core.monitor import monitor


# if __name__ == "__main__":
#     monitor()



import time

from src.myscreentracker.core.tracking_engine import TrackingEngine


def main():
    tracker = TrackingEngine(idle_threshold=10)

    print("ScreenTrack tracking started...")

    try:
        while True:
            tracker.update()

            print(tracker.get_usage_summary())

            time.sleep(2)

    except KeyboardInterrupt:
        print("\nStopping ScreenTrack...")

    finally:
        tracker.stop()

        print("\nFinal usage summary:")

        for application, duration in tracker.get_usage_summary().items():
            print(f"{application}: {duration / 60:.2f} minutes")


if __name__ == "__main__":
    main()
