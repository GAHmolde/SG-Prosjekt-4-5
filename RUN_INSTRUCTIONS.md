# How to Run the Study Buddy Application Locally

This document provides the instructions to run the backend and frontend servers for the Study Buddy application.

## Backend Setup

1.  **Navigate to the backend directory:**
    ```bash
    cd SG-Prosjekt-4-5/backend
    ```

2.  **Install dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

3.  **Configure environment variables:**
    Create a file named `.env` in the `SG-Prosjekt-4-5/backend` directory and add the following, replacing placeholders as needed:
    ```
    DATABASE_URL="sqlite:///../sql_app.db"
    SECRET_KEY="a-very-secret-key" 
    ```

4.  **Start the backend server:**
    From the `SG-Prosjekt-4-5/backend` directory, run:
    ```bash
    uvicorn main:app --reload
    ```
    The backend will typically be available at `http://127.0.0.1:8000`.

## Frontend Setup

1.  **Open a new terminal.**

2.  **Navigate to the frontend directory:**
    ```bash
    cd SG-Prosjekt-4-5/frontend
    ```

3.  **Install dependencies (if you haven't already):**
    ```bash
    npm install
    ```

4.  **Start the frontend server:**
    ```bash
    npm run dev
    ```
    The terminal will show a local URL (usually `http://localhost:5173`). Click on that link to open the application in your browser.
