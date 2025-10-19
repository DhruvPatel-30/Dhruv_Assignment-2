import os
import socket
from flask import Flask, request, jsonify, abort
from sqlalchemy import create_engine, Column, Integer, String
from sqlalchemy.orm import sessionmaker, declarative_base
from dotenv import load_dotenv
import logging

load_dotenv()

DB_USER = os.environ.get("DATABASE_USER", "root")
DB_PASS = os.environ.get("DATABASE_PASSWORD", "Dhruv3008")
DB_HOST = os.environ.get("DATABASE_HOST", "db")
DB_PORT = os.environ.get("DATABASE_PORT", "3306")
DB_NAME = os.environ.get("DATABASE_NAME", "appdb")

DATABASE_URL = f"mysql+pymysql://{DB_USER}:{DB_PASS}@{DB_HOST}:{DB_PORT}/{DB_NAME}"

# Logging
LOG_DIR = "/var/log/app"
os.makedirs(LOG_DIR, exist_ok=True)
LOG_FILE = os.path.join(LOG_DIR, "app.log")
logging.basicConfig(filename=LOG_FILE, level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")

# SQLAlchemy setup
Base = declarative_base()

class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True)
    first_name = Column(String(100), nullable=False)
    last_name = Column(String(100), nullable=False)

engine = create_engine(DATABASE_URL, pool_pre_ping=True)
SessionLocal = sessionmaker(bind=engine)

# Flask app
app = Flask(__name__)

@app.route("/")
def index():
    return jsonify({"message": "Welcome to Dhruv Assignment 2 API"}), 200

@app.route("/health")
def health():
    return jsonify({"status": "ok"})

@app.route("/user", methods=["GET"])
def user_info():
    return jsonify({
        "message": "Use POST method to create a user. Use /user/<id> to fetch a user."
    })

@app.route("/user", methods=["POST"])
def create_user():
    data = request.get_json() or {}
    if not data.get("first_name") or not data.get("last_name"):
        abort(400, "first_name and last_name required")
    session = SessionLocal()
    user = User(first_name=data["first_name"], last_name=data["last_name"])
    session.add(user)
    session.commit()
    logging.info("Created user id=%s name=%s %s", user.id, user.first_name, user.last_name)
    return jsonify({"id": user.id, "first_name": user.first_name, "last_name": user.last_name}), 201

@app.route("/user/<int:user_id>", methods=["GET"])
def get_user(user_id):
    session = SessionLocal()
    user = session.query(User).filter(User.id == user_id).first()
    if not user:
        abort(404)
    logging.info("Fetched user id=%s", user_id)
    return jsonify({"id": user.id, "first_name": user.first_name, "last_name": user.last_name})

@app.after_request
def add_server_header(response):
    response.headers["X-Server"] = socket.gethostname()
    return response

if __name__ == "__main__":
    Base.metadata.create_all(bind=engine)
    app.run(host="0.0.0.0", port=8000)
