from flask import Blueprint, render_template, request, redirect, url_for, flash
from werkzeug.security import generate_password_hash
from models import db, User, Admin

forgot_bp = Blueprint('forgot', __name__)

@forgot_bp.route('/user/forgot_password', methods=['GET', 'POST'])
def user_forgot_password():
    if request.method == 'POST':
        email = request.form['email']
        new_password = request.form['new_password']
        
        user = User.query.filter_by(email=email).first()
        if user:
            user.password_hash = generate_password_hash(new_password)
            db.session.commit()
            flash('Password updated successfully! You can now login with your new password.', 'success')
            return redirect(url_for('auth.user_login'))
        else:
            flash('Email not found in our records.', 'error')
    
    return render_template('user/forgot_password.html')

@forgot_bp.route('/admin/forgot_password', methods=['GET', 'POST'])
def admin_forgot_password():
    if request.method == 'POST':
        email = request.form['email']
        new_password = request.form['new_password']
        
        admin = Admin.query.filter_by(email=email).first()
        if admin:
            admin.password_hash = generate_password_hash(new_password)
            db.session.commit()
            flash('Password updated successfully! You can now login with your new password.', 'success')
            return redirect(url_for('auth.admin_login'))
        else:
            flash('Email not found in our records.', 'error')
    
    return render_template('admin/forgot_password.html')