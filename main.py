from fastapi import FastAPI, Depends, HTTPException, Request, Response
from fastapi.responses import HTMLResponse, RedirectResponse
from starlette.middleware.sessions import SessionMiddleware
from auth.config import SECRET_KEY
from auth.google_auth import oauth
from auth.security import create_access_token, verify_access_token

app = FastAPI(title="Datascan Auth Test")

# SessionMiddleware is required by Authlib for the state validation during OAuth
app.add_middleware(SessionMiddleware, secret_key=SECRET_KEY)

def get_current_user(request: Request):
    token = request.cookies.get("access_token")
    if not token:
        raise HTTPException(status_code=401, detail="Not authenticated")
    
    user_data = verify_access_token(token)
    if not user_data:
        raise HTTPException(status_code=401, detail="Invalid or expired token")
        
    return user_data

@app.get("/", response_class=HTMLResponse)
async def index(request: Request):
    user = None
    try:
        user = get_current_user(request)
    except HTTPException:
        pass
        
    if user:
        return f"""
        <h1>Welcome, {user.get('email')}</h1>
        <p><a href="/secure-data">View Secure Data</a></p>
        <p><a href="/logout">Logout</a></p>
        """
    return """
    <h1>Welcome to Datascan Auth Test</h1>
    <p><a href="/login">Login with Google</a></p>
    """

@app.get("/login")
async def login(request: Request):
    # Determine the redirect URI to callback
    redirect_uri = request.url_for('auth_callback')
    return await oauth.google.authorize_redirect(request, redirect_uri)

@app.get("/auth/callback")
async def auth_callback(request: Request, response: Response):
    try:
        # Get the token and user info from Google
        token = await oauth.google.authorize_access_token(request)
        user_info = token.get('userinfo')
        
        if not user_info:
            # Try to fetch user info if not in token
            user_info = await oauth.google.userinfo(token=token)
            
        # Create a signed token with itsdangerous
        session_data = {
            "sub": user_info.get("sub"),
            "email": user_info.get("email"),
            "name": user_info.get("name")
        }
        
        access_token = create_access_token(session_data)
        
        # We redirect the user and set the cookie in the response
        redirect = RedirectResponse(url="/")
        redirect.set_cookie(
            key="access_token", 
            value=access_token, 
            httponly=True,
            secure=False, # Set to True in production (HTTPS)
            samesite="lax",
            max_age=3600
        )
        return redirect
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@app.get("/logout")
async def logout():
    redirect = RedirectResponse(url="/")
    redirect.delete_cookie(key="access_token")
    return redirect

@app.get("/secure-data")
async def secure_data(user: dict = Depends(get_current_user)):
    return {
        "message": "This is highly secure data.",
        "user": user
    }
