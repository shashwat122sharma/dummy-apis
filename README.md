# Dummy APIs

This is a FastAPI-based project providing dummy APIs for users, products, and orders.

## Getting Started

### Prerequisites

- Python 3.7+
- pip

### Installation

1. Clone the repository.
2. Create a virtual environment (optional but recommended):
   ```bash
   python -m venv .venv
   source .venv/bin/activate  # On Windows: .venv\Scripts\activate
   ```
3. Install the dependencies:
   ```bash
   pip install -r requirements.txt
   ```

### Running the API

Start the FastAPI server by running:

```bash
python run.py
```

The server will start at `http://127.0.0.1:8080`.

### API Documentation (Swagger UI)

Once the server is running, you can access the interactive API documentation (Swagger UI) at:

[http://127.0.0.1:8080/docs](http://127.0.0.1:8080/docs)

Alternatively, you can access the ReDoc documentation at:

[http://127.0.0.1:8080/redoc](http://127.0.0.1:8080/redoc)
