import firebase_admin
from firebase_admin import credentials, firestore
from dotenv import load_dotenv
import os
import json

load_dotenv()

if not firebase_admin._apps:
    # Check if we're in production (Railway) or local development
    cred_env = os.getenv("FIREBASE_CREDENTIALS")
    
    if cred_env and cred_env.startswith("{"):
        # Production: FIREBASE_CREDENTIALS contains JSON string
        try:
            cred_dict = json.loads(cred_env)
            cred = credentials.Certificate(cred_dict)
        except json.JSONDecodeError as e:
            raise ValueError(f"Invalid JSON in FIREBASE_CREDENTIALS: {e}")
    else:
        # Local development: FIREBASE_CREDENTIALS contains file path
        if cred_env and os.path.exists(cred_env):
            cred = credentials.Certificate(cred_env)
        else:
            raise ValueError(f"Firebase credentials file not found: {cred_env}")
    
    firebase_admin.initialize_app(cred)

db = firestore.client()