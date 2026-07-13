import queue
import threading
import time
from dataclasses import dataclass

from telegram_api import (
    send_drowning_alert,
    send_rescue_completed,
)

# ============================================================
# Data Structure
# ============================================================

@dataclass
class TelegramAlert:
    pool_name: str
    section_number: str


@dataclass
class DroneCommand:
    x: int
    y: int


# ============================================================
# Shared Queue
# ============================================================

telegram_queue = queue.Queue()
drone_queue = queue.Queue()

stop_event = threading.Event()
drone_done = threading.Event()
telegram_done = threading.Event()

# ============================================================
# Detection Thread (Producer)
# ============================================================

def detection_thread_handler():

    while not stop_event.is_set():

        # Simulate AI detecting drowning every 5 seconds
        alert = TelegramAlert(
            pool_name="Pool A",
            section_number="Section 3"
        )

        coordinate = DroneCommand(
            x=3,
            y=5 
        )

        telegram_queue.put(alert)

        drone_queue.put(coordinate)

        # print("[Detection Thread] Alert generated.")
        # print("[Detection Thread] Drone command sent to (3, 5)")

        drone_done.wait()
        drone_done.clear()

        telegram_done.wait()
        telegram_done.clear()

        time.sleep(5)

# ============================================================
# Drone Thread
# ============================================================

def drone_thread_handler() -> None:

    while not stop_event.is_set():

        coordinate = drone_queue.get()

        print(f"Deploying drone to coordinate {coordinate.x},{coordinate.y}\n")

        drone_queue.task_done()

        drone_done.set()

        # time.sleep(1)

# ============================================================
# Telegram Thread (Consumer)
# ============================================================

def telegram_thread_handler():

    while not stop_event.is_set():

        # Wait until detection thread puts data into queue
        alert = telegram_queue.get()

        send_drowning_alert(alert.pool_name,alert.section_number)

        print("[Telegram Thread] Received alert")
        print(f"Pool : {alert.pool_name}")
        print(f"Section : {alert.section_number}")
        print()

        # Tell the queue this task is completed
        telegram_queue.task_done()

        telegram_done.set()

# ============================================================
# Thread Startup
# ============================================================

def start_threads():

    detection_thread = threading.Thread(
        target=detection_thread_handler,
        name="DetectionThread"
    )

    drone_thread = threading.Thread(
        target=drone_thread_handler,
        name="DroneThread"
    )

    telegram_thread = threading.Thread(
        target=telegram_thread_handler,
        name="TelegramThread"
    )

    detection_thread.start()
    drone_thread.start()
    telegram_thread.start()

    return [
        detection_thread,
        drone_thread,
        telegram_thread,
    ]

# ============================================================
# Main
# ============================================================

def main():

    threads = start_threads()

    try:
        while True:
            time.sleep(1)

    except KeyboardInterrupt:

        stop_event.set()

        for thread in threads:
            thread.join()

        print("System stopped.")

if __name__ == "__main__":
    main()