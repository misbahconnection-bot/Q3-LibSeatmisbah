from fastapi import FastAPI
from pydantic import BaseModel
from uuid import uuid4
import time

from worker import start_worker, add_booking, get_queue_status

app = FastAPI()

# Start background worker
start_worker()


class Booking(BaseModel):
    student_id: str
    seat_id: str


@app.get("/")
def home():
    return {"message": "LibSeat Booking API is running"}


# V1: Synchronous booking
@app.post("/v1/book")
def book_v1(data: Booking):
    time.sleep(0.1)

    return {
        "status": "confirmed",
        "student_id": data.student_id,
        "seat_id": data.seat_id,
        "booking_id": str(uuid4())
    }


# V2: Queue-based booking
@app.post("/v2/book")
def book_v2(data: Booking):
    request_id = str(uuid4())

    add_booking({
        "request_id": request_id,
        "student_id": data.student_id,
        "seat_id": data.seat_id
    })

    return {
        "status": "received",
        "request_id": request_id
    }


# Check background worker progress
@app.get("/queue-status")
def queue_status():
    return get_queue_status()