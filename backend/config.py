import os

class Config:
    SECRET_KEY = "trekking_secret_key_123"
    SQLALCHEMY_DATABASE_URI = "sqlite:///trekking.db"
    SQLALCHEMY_TRACK_MODIFICATIONS = False # Esse ye hota hai ki ham jo db me multiple changes karte hai to db us changes ko bhi track karta hai to uss changes ko hame track nhi karna hai faltu me memory fill hone ga

    JWT_SECRET_KEY = "jwt_secret_trek_456"