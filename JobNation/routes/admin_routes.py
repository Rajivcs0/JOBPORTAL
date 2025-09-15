from flask import Blueprint, render_template, request, redirect, url_for, flash, session
from flask_login import login_required, current_user
from models import db, Job, Application, Admin
from datetime import datetime

admin_bp = Blueprint('admin', __name__)

def admin_required(f):
    def decorated_function(*args, **kwargs):
        if session.get('user_type') != 'admin':
            flash('Access denied. Admin login required.', 'error')
            return redirect(url_for('auth.admin_login'))
        return f(*args, **kwargs)
    decorated_function.__name__ = f.__name__
    return decorated_function

@admin_bp.route('/dashboard')
@login_required
@admin_required
def dashboard():
    total_jobs = Job.query.filter_by(admin_id=current_user.id).count()
    active_jobs = Job.query.filter_by(admin_id=current_user.id, is_active=True).count()
    total_applications = Application.query.join(Job).filter(Job.admin_id == current_user.id).count()
    pending_applications = Application.query.join(Job).filter(Job.admin_id == current_user.id, Application.status == 'pending').count()
    
    recent_jobs = Job.query.filter_by(admin_id=current_user.id).order_by(Job.posted_date.desc()).limit(5).all()
    recent_applications = Application.query.join(Job).filter(Job.admin_id == current_user.id).order_by(Application.applied_date.desc()).limit(5).all()
    
    return render_template('admin/dashboard.html', 
                         total_jobs=total_jobs,
                         active_jobs=active_jobs,
                         total_applications=total_applications,
                         pending_applications=pending_applications,
                         recent_jobs=recent_jobs,
                         recent_applications=recent_applications)

@admin_bp.route('/post_job', methods=['GET', 'POST'])
@login_required
@admin_required
def post_job():
    if request.method == 'POST':
        job = Job(
            title=request.form['title'],
            company=request.form['company'],
            location=request.form['location'],
            salary=request.form['salary'],
            description=request.form['description'],
            requirements=request.form['requirements'],
            job_type=request.form['job_type'],
            admin_id=current_user.id
        )
        db.session.add(job)
        db.session.commit()
        
        flash('Job posted successfully!', 'success')
        return redirect(url_for('admin.manage_jobs'))
    
    return render_template('admin/post_jobs.html')

@admin_bp.route('/manage_jobs')
@login_required
@admin_required
def manage_jobs():
    page = request.args.get('page', 1, type=int)
    jobs = Job.query.filter_by(admin_id=current_user.id).order_by(Job.posted_date.desc()).paginate(
        page=page, per_page=10, error_out=False)
    return render_template('admin/manage_jobs.html', jobs=jobs)

@admin_bp.route('/view_applicants/<int:job_id>')
@login_required
@admin_required
def view_applicants(job_id):
    job = Job.query.filter_by(id=job_id, admin_id=current_user.id).first_or_404()
    applications = Application.query.filter_by(job_id=job_id).order_by(Application.applied_date.desc()).all()
    return render_template('admin/view_applicants.html', job=job, applications=applications)

@admin_bp.route('/update_application_status/<int:application_id>', methods=['POST'])
@login_required
@admin_required
def update_application_status(application_id):
    application = Application.query.get_or_404(application_id)
    
    # Verify this application belongs to admin's job
    if application.job.admin_id != current_user.id:
        flash('Access denied', 'error')
        return redirect(url_for('admin.dashboard'))
    
    status = request.form['status']
    admin_response = request.form.get('admin_response', '')
    
    application.status = status
    application.admin_response = admin_response
    application.response_date = datetime.utcnow()
    
    db.session.commit()
    flash(f'Application {status} successfully!', 'success')
    return redirect(url_for('admin.view_applicants', job_id=application.job_id))

@admin_bp.route('/profile')
@login_required
@admin_required
def profile():
    return render_template('admin/profile.html', admin=current_user)

@admin_bp.route('/update_profile', methods=['GET', 'POST'])
@login_required
@admin_required
def update_profile():
    if request.method == 'POST':
        current_user.username = request.form['username']
        current_user.email = request.form['email']
        current_user.organization_name = request.form['organization_name']
        
        db.session.commit()
        flash('Profile updated successfully!', 'success')
        return redirect(url_for('admin.profile'))
    
    return render_template('admin/update_profile.html', admin=current_user)

@admin_bp.route('/toggle_job_status/<int:job_id>', methods=['POST'])
@login_required
@admin_required
def toggle_job_status(job_id):
    job = Job.query.filter_by(id=job_id, admin_id=current_user.id).first_or_404()
    job.is_active = not job.is_active
    db.session.commit()
    
    status = 'activated' if job.is_active else 'deactivated'
    flash(f'Job {status} successfully!', 'success')
    return redirect(url_for('admin.manage_jobs'))

@admin_bp.route('/application/<int:application_id>')
@login_required
@admin_required
def get_application_details(application_id):
    from flask import jsonify
    application = Application.query.get_or_404(application_id)
    
    # Verify this application belongs to admin's job
    if application.job.admin_id != current_user.id:
        return jsonify({'error': 'Access denied'}), 403
    
    return jsonify({
        'applicant_name': application.applicant.username,
        'applicant_email': application.applicant.email,
        'applied_date': application.applied_date.strftime('%B %d, %Y'),
        'cover_letter': application.cover_letter or 'No cover letter provided',
        'resume_filename': application.resume_filename,
        'status': application.status,
        'admin_response': application.admin_response or ''
    })