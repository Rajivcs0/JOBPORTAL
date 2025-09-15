from flask import Blueprint, render_template, request, redirect, url_for, flash, session, send_file
from flask_login import login_required, current_user
from werkzeug.utils import secure_filename
from models import db, Job, Application, User
import os
from utils.pdf_generator import generate_job_pdf

user_bp = Blueprint('user', __name__)

def user_required(f):
    def decorated_function(*args, **kwargs):
        if session.get('user_type') != 'user':
            flash('Access denied. User login required.', 'error')
            return redirect(url_for('auth.user_login'))
        return f(*args, **kwargs)
    decorated_function.__name__ = f.__name__
    return decorated_function

@user_bp.route('/dashboard')
@login_required
@user_required
def dashboard():
    recent_jobs = Job.query.filter_by(is_active=True).order_by(Job.posted_date.desc()).limit(5).all()
    user_applications = Application.query.filter_by(user_id=current_user.id).order_by(Application.applied_date.desc()).limit(5).all()
    return render_template('user/dashboard.html', recent_jobs=recent_jobs, applications=user_applications)

@user_bp.route('/jobs')
@login_required
@user_required
def jobs():
    page = request.args.get('page', 1, type=int)
    jobs = Job.query.filter_by(is_active=True).order_by(Job.posted_date.desc()).paginate(
        page=page, per_page=10, error_out=False)
    return render_template('user/jobs.html', jobs=jobs)

@user_bp.route('/apply/<int:job_id>', methods=['GET', 'POST'])
@login_required
@user_required
def apply_job(job_id):
    job = Job.query.get_or_404(job_id)
    
    # Check if already applied
    existing_application = Application.query.filter_by(user_id=current_user.id, job_id=job_id).first()
    if existing_application:
        flash('You have already applied for this job', 'warning')
        return redirect(url_for('user.jobs'))
    
    if request.method == 'POST':
        cover_letter = request.form['cover_letter']
        resume_file = request.files.get('resume')
        
        resume_filename = None
        if resume_file and resume_file.filename:
            filename = secure_filename(resume_file.filename)
            resume_filename = f"{current_user.id}_{job_id}_{filename}"
            resume_file.save(os.path.join('uploads', resume_filename))
        
        # Create application
        application = Application(
            user_id=current_user.id,
            job_id=job_id,
            cover_letter=cover_letter,
            resume_filename=resume_filename
        )
        db.session.add(application)
        db.session.commit()
        
        flash('Application submitted successfully!', 'success')
        return redirect(url_for('user.jobs'))
    
    return render_template('user/application.html', job=job)

@user_bp.route('/download_job_pdf/<int:job_id>')
@login_required
@user_required
def download_job_pdf(job_id):
    job = Job.query.get_or_404(job_id)
    pdf_buffer = generate_job_pdf(job)
    
    return send_file(
        pdf_buffer,
        as_attachment=True,
        download_name=f"{job.title}_{job.company}.pdf",
        mimetype='application/pdf'
    )

@user_bp.route('/profile')
@login_required
@user_required
def profile():
    return render_template('user/profile.html', user=current_user)

@user_bp.route('/update_profile', methods=['GET', 'POST'])
@login_required
@user_required
def update_profile():
    if request.method == 'POST':
        current_user.username = request.form['username']
        current_user.email = request.form['email']
        current_user.skills = request.form['skills']
        
        db.session.commit()
        flash('Profile updated successfully!', 'success')
        return redirect(url_for('user.profile'))
    
    return render_template('user/update_profile.html', user=current_user)

@user_bp.route('/applications')
@login_required
@user_required
def my_applications():
    applications = Application.query.filter_by(user_id=current_user.id).order_by(Application.applied_date.desc()).all()
    return render_template('user/my_applications.html', applications=applications)