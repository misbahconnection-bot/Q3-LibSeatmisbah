# Q3 - LibSeat Booking API Performance Testing

## 1. Project Overview

LibSeat is a library seat booking API developed using **Python and FastAPI**. This project compares two approaches to handling booking requests:

- **V1 – Synchronous Booking:** The API processes the booking request directly and returns a confirmation.
- **V2 – Asynchronous Booking:** The API places the booking request into a background queue and immediately returns a received response. A worker processes the request separately.

The purpose of this project is to compare the performance of both approaches under different user loads using Locust.

## 2. Requirements

The project requires:

- Python 3.10 or later
- FastAPI
- Uvicorn
- Locust

## 3. Project Structure

```text
Q3-LibSeat/
│
├── main.py
├── worker.py
├── locustfile.py
├── requirements.txt
├── README.md
└── venv/
```

## 4. Installation

### Step 1: Open the project folder

Open Windows CMD and execute:

```cmd
cd /d D:\Q3-LibSeat
```

### Step 2: Create a virtual environment

```cmd
python -m venv venv
```

### Step 3: Activate the virtual environment

```cmd
venv\Scripts\activate
```

### Step 4: Install dependencies

```cmd
pip install -r requirements.txt
```

## 5. Running the FastAPI Server

Open the first CMD terminal, activate the virtual environment, and execute:

```cmd
uvicorn main:app --host 127.0.0.1 --port 8000
```

The API will run at:

`http://127.0.0.1:8000`

Open the following URL to test the API using Swagger:

`http://127.0.0.1:8000/docs`

### Available API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Checks API availability |
| POST | `/v1/book` | Processes a synchronous booking |
| POST | `/v2/book` | Adds a booking request to the background queue |
| GET | `/queue-status` | Displays pending and processed bookings |

## 6. Running Locust Tests

Keep the FastAPI server running in the first terminal.

Open a **second CMD terminal** and execute:

```cmd
cd /d D:\Q3-LibSeat
venv\Scripts\activate
```

### V1 - Synchronous Testing

Select V1:

```cmd
set API_VERSION=v1
```

Start Locust:

```cmd
locust -f locustfile.py --host http://127.0.0.1:8000
```

Open the Locust dashboard:

`http://localhost:8089`

Run the following tests:

- Test 1: 100 users
- Test 2: 200 users

Use a spawn rate of 10 users per second and a test duration of 60 seconds.

### V2 - Asynchronous Testing

Stop the current Locust process using `Ctrl + C`.

Select V2:

```cmd
set API_VERSION=v2
```

Start Locust again:

```cmd
locust -f locustfile.py --host http://127.0.0.1:8000
```

Open `http://localhost:8089` and run:

- Test 3: 100 users
- Test 4: 200 users

Use the same spawn rate and test duration as V1 to maintain a fair comparison.

**Important:** Keep the Locust settings identical for V1 and V2.

## 7. Performance Results

Record the actual results displayed by Locust after completing all four tests.

| API Version | Users | Requests | Failures | Median Response (ms) | p95 Response (ms) | Requests/sec |
|---|---:|---:|---:|---:|---:|---:|
| V1 | 100 | [Actual] | [Actual] | [Actual] | [Actual] | [Actual] |
| V1 | 200 | [Actual] | [Actual] | [Actual] | [Actual] | [Actual] |
| V2 | 100 | [Actual] | [Actual] | [Actual] | [Actual] | [Actual] |
| V2 | 200 | [Actual] | [Actual] | [Actual] | [Actual] | [Actual] |

### Performance Target

The target p95 response time is **1,000 milliseconds (1 second) or less**.

P95 response time means that 95% of requests are completed within the reported time.

### Queue Monitoring

To check the V2 background queue, open:

`http://127.0.0.1:8000/queue-status`

The response displays:

- `pending`: Number of bookings waiting for processing.
- `processed`: Number of bookings processed by the background worker.

## 8. Results Summary

Complete this section after running the Locust tests.

- **V1 at 100 users:** [Write your actual observation.]
- **V1 at 200 users:** [Write your actual observation.]
- **V2 at 100 users:** [Write your actual observation.]
- **V2 at 200 users:** [Write your actual observation.]

**Comparison:** [Explain which version achieved a better p95 response time and how performance changed when the number of users increased.]

**Conclusion:** [State whether the 1-second p95 target was achieved and which approach is more suitable based on your measured results.]

## 9. Trade-offs and Limitations

### V1 - Synchronous Approach

- Booking processing happens during the API request.
- The user receives a booking confirmation directly.
- Processing time can increase when many requests arrive simultaneously.

### V2 - Asynchronous Approach

- The API acknowledges requests without waiting for background processing.
- Background workers process requests separately.
- The user receives `received`, not a final booking confirmation.
- The current queue is stored in memory, so pending requests can be lost if the application stops or crashes.
- A production system should use a durable message queue and persistent booking storage.

## 10. Technologies Used

- Python
- FastAPI
- Uvicorn
- Locust
- Python Queue and Threading

## 11. Conclusion

This project demonstrates two approaches to handling library seat booking requests. Locust is used to compare their performance at 100 and 200 concurrent users. The final decision should be based on actual load-testing results, especially p95 response time, request failures, and throughput.