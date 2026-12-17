import firebase_admin
from firebase_admin import credentials, firestore
import os, json

db = None

creds_json = os.getenv("FIREBASE_CREDENTIALS_JSON")
if creds_json:
    cred = credentials.Certificate(json.loads(creds_json))
    firebase_admin.initialize_app(cred)
    db = firestore.client()
else:
    key_path = os.getenv("FIREBASE_KEY_PATH", "serviceAccountKey.json")
    if os.path.exists(key_path):
        cred = credentials.Certificate(key_path)
        firebase_admin.initialize_app(cred)
        db = firestore.client()
    else:
        print(f"[Roader] AVISO: '{key_path}' no encontrado. Firebase desactivado.")
