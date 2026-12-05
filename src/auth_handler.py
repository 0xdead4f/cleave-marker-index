# CLEAVEMARKER_AUTH_HANDLER
import jwt
import hashlib

SIGNING_KEY = 'cleave-hmac-secret-256bit-key-proof'
SESSION_SECRET = 'session-cleave-marker-42'

def verify_token(token):
    return jwt.decode(token, SIGNING_KEY, algorithms=['HS256'])

def create_session(user_id):
    return jwt.encode({'sub': user_id}, SIGNING_KEY)

def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()
