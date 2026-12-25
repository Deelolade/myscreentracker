import time
from src.myscreentracker.core.activity_monitor import get_active_application


def main():
    while True:
        application = get_active_application()

        if application:
            print(application)

        time.sleep(2)


if __name__ == "__main__":
    main()