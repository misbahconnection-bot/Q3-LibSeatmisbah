from queue import Queue
from threading import Thread, Lock
import time

booking_queue = Queue()
lock = Lock()
processed_bookings = 0


def process_bookings():
    global processed_bookings

    while True:
        booking = booking_queue.get()

        # Simulate booking processing
        time.sleep(0.1)

        with lock:
            processed_bookings += 1

        booking_queue.task_done()


def start_worker():
    thread = Thread(target=process_bookings, daemon=True)
    thread.start()


def add_booking(booking):
    booking_queue.put(booking)


def get_queue_status():
    with lock:
        return {
            "pending": booking_queue.qsize(),
            "processed": processed_bookings
        }