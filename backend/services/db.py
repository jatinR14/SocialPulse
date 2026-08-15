import os
import certifi
from pymongo import MongoClient
from pymongo.server_api import ServerApi
from dotenv import load_dotenv

load_dotenv()

MONGODB_URI = os.getenv("MONGODB_URI")

_client = None


def get_client() -> MongoClient:
    global _client
    if _client is None:
        if not MONGODB_URI:
            raise RuntimeError(
                "MONGODB_URI is not set. Copy backend/.env.example to "
                "backend/.env and fill in your real connection string."
            )
        _client = MongoClient(
    MONGODB_URI,
    server_api=ServerApi("1"),
    tlsCAFile=certifi.where(),
)
    return _client


def get_db():
    return get_client()["socialpulse"]


def ping() -> bool:
    get_client().admin.command("ping")
    return True