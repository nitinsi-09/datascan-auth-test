# Datascan Auth Test

A FastAPI application demonstrating Google OAuth 2.0 integration using `authlib` and secure session token generation using `itsdangerous`.

## Features
- Google OAuth 2.0 login.
- Secure, signed session tokens stored in HTTP-only cookies.
- Protected endpoints requiring valid tokens.

## Prerequisites
- Python 3.10+
- A Google Cloud Platform (GCP) project with the OAuth 2.0 API enabled.

## Setup

1. **Create a virtual environment:**
   ```bash
   python -m venv .venv
   .\.venv\Scripts\activate  # On Windows
   # source .venv/bin/activate  # On macOS/Linux
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Configure Environment Variables:**
   Open the `.env` file and provide your credentials:
   - `GOOGLE_CLIENT_ID`: Your GCP OAuth 2.0 Client ID.
   - `GOOGLE_CLIENT_SECRET`: Your GCP OAuth 2.0 Client Secret.
   - `SECRET_KEY`: A secure random string used to sign session cookies.

4. **Configure Google OAuth Redirect URI:**
   In your Google Cloud Console, navigate to your OAuth 2.0 Client ID and ensure the following URL is added to the **Authorized redirect URIs**:
   ```text
   http://localhost:8000/auth/callback
   ```

## Running the Application

Start the FastAPI server using `uvicorn`:
```bash
uvicorn main:app --reload
```

The application will be available at [http://localhost:8000](http://localhost:8000).
- Visit `/` to see the home page.
- Visit `/login` to initiate the Google OAuth flow.
- Visit `/secure-data` (after logging in) to view protected content.
- Visit `/logout` to clear your session.
