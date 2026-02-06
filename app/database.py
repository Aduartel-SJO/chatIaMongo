from pymongo import MongoClient

# --- Conexión NoSQL (MongoDB) ---
client = MongoClient("mongodb://localhost:27017")
db = client["ia_chat"]
collectionInteraccion = db["interacciones"]
respuestasCollection = db["model_responses"]
usersCollection = db["users"]