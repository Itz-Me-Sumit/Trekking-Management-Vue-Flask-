from flask import Flask
from extensions import db , jwt
from flask_cors import CORS # ye vuejs and flask ke comunation ke liye hai
from config import Config

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)
    # putting all config class settings to app

    # Extensions initialize
    db.init_app(app) # Connecting DB to app
    jwt.init_app(app) # Connecting JWT to app
    CORS(app) # ye kehta hai ki vueJs ke url(localhost:5173) se aane wale requests ko allow karo 

    # Blueprints
    from routes.auth import auth_bp
    app.register_blueprint(auth_bp , url_prefix='/api/auth')

    return app

if __name__ == "__main__":
    app = create_app()
    app.run(debug=True)