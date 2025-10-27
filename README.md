# Preethi Apparel AI Assistant

A simple web application for garment customer chat and production task logging.

## Features

- Customer chat with rule-based AI responses
- Production task logging to Excel
- Web UI for interaction

## Setup

1. **Clone or download the project.**

2. **Backend Setup:**
   - Navigate to `backend/` directory.
   - Create a virtual environment: `python -m venv venv`
   - Activate it: `venv\Scripts\activate` (Windows) or `source venv/bin/activate` (Linux/Mac)
   - Install dependencies: `pip install -r requirements.txt`
   - Copy `.env` from root and adjust values if needed.

3. **Frontend Setup:**
   - No setup required, it's plain HTML/JS/CSS.
   - Open `frontend/index.html` in a browser, or serve it (e.g., with a simple HTTP server).

4. **Run the Application:**
   - Start backend: `python app.py` (from backend directory)
   - Open frontend in browser at `http://127.0.0.1:3000` (or your configured port)

## Configuration

Edit `.env` file for:
- BACKEND_HOST: Host for backend server
- BACKEND_PORT: Port for backend server
- FRONTEND_ORIGIN: Allowed CORS origin
- DATA_DIR: Directory for Excel files
- DEBUG: Set to False for production

## API Endpoints

- `POST /api/chat`: Send customer message, get AI reply
- `POST /api/production`: Log production task
- `GET /`: Service info

## Notes

- Logs are saved to Excel files in `backend/data/`
- For production, consider using a database instead of Excel
- Add authentication and rate limiting for security
