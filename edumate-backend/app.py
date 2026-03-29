from flask import Flask
from flask_pymongo import PyMongo
from flask_cors import CORS
from config import Config

from routes.auth_routes import auth_bp
from routes.dashboard_routes import dashboard_bp
from routes.face_routes import face_bp
from routes.stress_routes import stress_bp
from routes.report_routes import report_bp

# ✅ Create app FIRST
app = Flask(__name__)

# ✅ CORS (allow frontend)
CORS(app)

# ✅ Config
app.config.from_object(Config)

# ✅ Mongo
mongo = PyMongo(app)
app.mongo = mongo

# ✅ Register blueprints
app.register_blueprint(auth_bp, url_prefix="/api/auth")
app.register_blueprint(dashboard_bp, url_prefix="/api")
app.register_blueprint(face_bp, url_prefix="/api/face")
app.register_blueprint(stress_bp, url_prefix="/api/stress")

# ✅ REPORT ROUTE (IMPORTANT)
app.register_blueprint(report_bp, url_prefix="/api/report")

@app.route("/test")
def test():
    return "Backend OK"

if __name__ == "__main__":
    app.run(debug=True)