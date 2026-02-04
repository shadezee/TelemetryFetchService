# Telemetry Fetch Service

This project implements an **async Python service** that fetches telemetry data for devices from a mock EnergyGrid API while respecting **strict API constraints** such as batching, rate limits, and request signing.

---

## Idea
- **Request signing** using MD5 (`url + secret + timestamp`)
- **Batch processing** (max 10 devices per request)
- **Retry logic** (one retry for transient failures)
- **Partial success handling** (failed batches don’t block successful ones)
- Fully **async** using `httpx.AsyncClient`
- **Secrets have been hardcoded for easy simulation**, but can be fetched from a secrets manager in a prod environment.
---

## Project Structure

The project is structured as follows:

```bash
.
├── README.md
├── requirements.txt
├── main.py
├── src
│   ├── __init__.py
│   ├── service.py -- business logic
│   ├── routes.py -- API endpoint
└── .env -- in actual scenario
```

---

## Instructions for running the solution
  #### 1. Clone the repository
  ```
    git clone https://github.com/shadezee/TelemetryFetchService.git
  ```

  #### 2. Create a virtual environment
  ```
    python -m venv .venv
  ```

  #### 3. Activate the virtual environment
  ```
    # Windows powershell
    .venv\Scripts\activate

    # macOS/Linux
    source .venv/bin/activate
  ```

  #### 4. Install dependencies
  ```
    pip install -r requirements.txt
  ```

  #### 5. Run the application 
  ```
    uvicorn main:APP --port 9090 --reload 
  ```

  #### 6. Paste the given cURL into postman or any other tool
  ```
    curl --location 'http://127.0.0.1:9090/api/get-telemetry'
  ```
