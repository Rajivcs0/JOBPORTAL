from flask import Blueprint, render_template, request, redirect, url_for, flash, session
from flask_login import login_user, logout_user, login_required
from werkzeug.security import generate_password_hash, check_password_hash
from models import db, User, Admin
from utils.email_validator import validate_gmail

auth_bp = Blueprint('auth', __name__)

@auth_bp.route('/login_choice')
def login_choice():
    return render_template('login_choice.html')

@auth_bp.route('/user/register', methods=['GET', 'POST'])
def user_register():
    if request.method == 'POST':
        username = request.form['username']
        email = request.form['email']
        password = request.form['password']
        skills = request.form.get('skills', '')
        
        # Validate Gmail
        if not validate_gmail(email):
            flash('This email is not valid to register into this website', 'error')
            return render_template('user/register.html')
        
        # Check if user exists
        if User.query.filter_by(email=email).first():
            flash('Email already registered', 'error')
            return render_template('user/register.html')
        
        # Create new user
        user = User(
            username=username,
            email=email,
            password_hash=generate_password_hash(password),
            skills=skills
        )
        db.session.add(user)
        db.session.commit()
        
        flash('Registration successful!', 'success')
        return redirect(url_for('auth.user_login'))
    
    return render_template('user/register.html')

@auth_bp.route('/user/login', methods=['GET', 'POST'])
def user_login():
    if request.method == 'POST':
        email = request.form['email']
        password = request.form['password']
        
        user = User.query.filter_by(email=email).first()
        
        if user and check_password_hash(user.password_hash, password):
            login_user(user)
            session['user_type'] = 'user'
            return redirect(url_for('user.dashboard'))
        else:
            flash('Invalid email or password', 'error')
    
    return render_template('user/login.html')

@auth_bp.route('/admin/register', methods=['GET', 'POST'])
def admin_register():
    if request.method == 'POST':
        username = request.form['username']
        email = request.form['email']
        password = request.form['password']
        organization_name = request.form.get('organization_name', '')
        
        # Validate Gmail
        if not validate_gmail(email):
            flash('This email is not valid to register into this website', 'error')
            return render_template('admin/register.html')
        
        # Check if admin exists
        if Admin.query.filter_by(email=email).first():
            flash('Email already registered', 'error')
            return render_template('admin/register.html')
        
        # Create new admin
        admin = Admin(
            username=username,
            email=email,
            password_hash=generate_password_hash(password),
            organization_name=organization_name
        )
        db.session.add(admin)
        db.session.commit()
        
        flash('Registration successful!', 'success')
        return redirect(url_for('auth.admin_login'))
    
    return render_template('admin/register.html')

@auth_bp.route('/admin/login', methods=['GET', 'POST'])
def admin_login():
    if request.method == 'POST':
        email = request.form['email']
        password = request.form['password']
        
        admin = Admin.query.filter_by(email=email).first()
        
        if admin and check_password_hash(admin.password_hash, password):
            login_user(admin)
            session['user_type'] = 'admin'
            return redirect(url_for('admin.dashboard'))
        else:
            flash('Invalid email or password', 'error')
    
    return render_template('admin/login.html')

@auth_bp.route('/logout')
@login_required
def logout():
    session.pop('user_type', None)
    logout_user()
    return redirect(url_for('landing'))