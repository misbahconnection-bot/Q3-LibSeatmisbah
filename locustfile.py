from locust import HttpUser, task, between
import os
import uuid

# Select which API version to test
API_VERSION = os.getenv("API_VERSION", "v1")


class BookingUser(HttpUser):

    # Each user waits between 1 and 2 seconds
    wait_time = between(1, 2)

    @task
    def create_booking(self):

        student_id = "STU-" + uuid.uuid4().hex[:8]
        seat_id = "SEAT-" + uuid.uuid4().hex[:8]

        self.client.post(
            f"/{API_VERSION}/book",
            json={
                "student_id": student_id,
                "seat_id": seat_id
            },
            name=f"/{API_VERSION}/book"
        )