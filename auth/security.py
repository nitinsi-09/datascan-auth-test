from itsdangerous import URLSafeTimedSerializer, BadSignature, SignatureExpired
from auth.config import SECRET_KEY

serializer = URLSafeTimedSerializer(SECRET_KEY)

def create_access_token(data: dict) -> str:
    """Creates a signed token using itsdangerous."""
    return serializer.dumps(data)

def verify_access_token(token: str, max_age: int = 3600) -> dict | None:
    """Verifies and decodes a signed token. max_age is in seconds."""
    try:
        # Load the data and ensure it hasn't expired
        data = serializer.loads(token, max_age=max_age)
        return data
    except SignatureExpired:
        # Token is valid but expired
        return None
    except BadSignature:
        # Token is invalid
        return None
