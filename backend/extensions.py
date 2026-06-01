from flask_sqlalchemy import SQLAlchemy
from flask_jwt_extended import JWTManager
from flask_cors import CORS # Flask origins se Vuejs oregin me data bhjne ke liye use hua hai

db = SQLAlchemy()
jwt = JWTManager()