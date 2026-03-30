# SignBridge AI Backend

This is the Python 3.9 backend for the SignBridge AI iOS application, built using Flask, SQLAlchemy, and SQLite.

## Project Structure

- `app/`: Contains the Flask application code.
  - `main.py`: Entry point for creating the app and registering blueprints.
  - `database.py`: Database configuration and session setup.
  - `models.py`: SQLAlchemy database models.
  - `auth_routes.py`: Endpoints for user authentication (Login, Signup, Forgot Password).
  - `post_routes.py`: Endpoints for community posts (Get, Create, Delete).
  - `feedback_routes.py`: Endpoints for submitting and fetching feedback.
  - `utils.py`: Utility functions for hashing passwords.
- `run.py`: Script to run the Flask development server.
- `ai/`: Placeholder folder for future AI scripts (Sign Language Detection).
- `requirements.txt`: List of dependencies.

## Setup Instructions

### 1. Prerequisites
- Python 3.9+ installed on your system.
- Pip (Python package manager).

### 2. Install Dependencies
Navigate to the backend folder and run:
```bash
pip install -r requirements.txt
```

### 3. Run the Server
Start the backend server using the run script:
```bash
python3 run.py
```
The server will start on `http://0.0.0.0:5001`.

### 4. Access API
Once the server is running, you can access the base endpoint at:
- Base URL: [http://127.0.0.1:5001/](http://127.0.0.1:5001/)

## AI Integration (Upcoming)
The `ai/` folder is reserved for sign language detection scripts that use `mediapipe`, `opencv`, `numpy`, and `scikit-learn`.

## Database
The backend uses a local SQLite database (`signbridge.db`). It is automatically created when the server starts for the first time.
