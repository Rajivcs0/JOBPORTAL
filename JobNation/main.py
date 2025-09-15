from flask import Flask, render_template, request, redirect, url_for, session, flash, jsonify, send_file
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager, UserMixin, login_user, login_required, logout_user, current_user
from werkzeug.security import generate_password_hash, check_password_hash
from werkzeug.utils import secure_filename
from email_validator import validate_email, EmailNotValidError
import os
import sqlite3
from datetime import datetime
import requests
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import letter
import io

# Import route modules
from routes.auth_routes import auth_bp
from routes.user_routes import user_bp  
from routes.admin_routes import admin_bp
from routes.forgot_password_routes import forgot_bp
from models import db, User, Admin, Job, Application

app = Flask(__name__)
app.config['SECRET_KEY'] = os.environ.get('SESSION_SECRET', 'your-secret-key-here')
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///job_nation.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['UPLOAD_FOLDER'] = 'uploads'

# Ensure upload directory exists
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

# Initialize extensions
db.init_app(app)
login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = 'auth.login_choice'
login_manager.login_message = 'Please log in to access this page.'
login_manager.login_message_category = 'info'

@login_manager.user_loader
def load_user(user_id):
    # Parse the prefixed user ID to avoid collision
    if user_id.startswith('u:'):
        return User.query.get(int(user_id[2:]))
    elif user_id.startswith('a:'):
        return Admin.query.get(int(user_id[2:]))
    return None

# Register blueprints
app.register_blueprint(auth_bp, url_prefix='/auth')
app.register_blueprint(user_bp, url_prefix='/user')
app.register_blueprint(admin_bp, url_prefix='/admin')
app.register_blueprint(forgot_bp, url_prefix='')

@app.route('/')
def landing():
    return render_template('landing.html')

@app.route('/health')
def health_check():
    return jsonify({'status': 'healthy', 'message': 'Job Nation is running!'})

# Create database tables
with app.app_context():
    db.create_all()

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)