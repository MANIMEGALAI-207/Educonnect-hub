from flask import Flask, render_template, redirect, url_for, flash, request, session, jsonify, send_file
from flask_login import LoginManager, login_user, logout_user, login_required, current_user, UserMixin
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime, timedelta
from werkzeug.security import generate_password_hash, check_password_hash
import os
import secrets
import enum
from enum import Enum
import io
import csv
import random
import string

# Initialize Flask app
app = Flask(__name__)
app.config['SECRET_KEY'] = 'dev-secret-key-12345'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///educonnect.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['UPLOAD_FOLDER'] = 'static/uploads'
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024

db = SQLAlchemy(app)
login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = 'login'
login_manager.login_message = 'Please login to access this page.'

os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)


# ============= DATABASE MODELS =============

class User(UserMixin, db.Model):
    __tablename__ = 'users'
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(100), unique=True, nullable=False)
    password_hash = db.Column(db.String(200), nullable=False)
    role = db.Column(db.String(20), nullable=False)
    phone = db.Column(db.String(15), default='')
    profile_pic = db.Column(db.String(200), default='default.jpg')
    is_approved = db.Column(db.Boolean, default=False)
    is_active = db.Column(db.Boolean, default=True)
    wallet_balance = db.Column(db.Float, default=0.0)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    expertise = db.Column(db.String(200))
    qualification = db.Column(db.String(200))
    kyc_document = db.Column(db.String(200))
    
    courses_taught = db.relationship('Course', backref='trainer', lazy=True)
    
    def set_password(self, password):
        self.password_hash = generate_password_hash(password)
    
    def check_password(self, password):
        return check_password_hash(self.password_hash, password)
    
    def is_admin(self):
        return self.role == 'admin'
    
    def is_trainer(self):
        return self.role == 'trainer'
    
    def is_student(self):
        return self.role == 'student'
    
    def get_full_name(self):
        return self.name


class Course(db.Model):
    __tablename__ = 'courses'
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    description = db.Column(db.Text, nullable=False, default='No description provided')
    price = db.Column(db.Float, default=0.0)
    duration = db.Column(db.Integer, default=10)
    original_price = db.Column(db.Float, default=None)
    discount_percent = db.Column(db.Float, default=0)
    commission_percent = db.Column(db.Float, default=10)
    category = db.Column(db.String(100))
    thumbnail = db.Column(db.String(200), default='course_default.jpg')
    syllabus_url = db.Column(db.String(200))
    trainer_id = db.Column(db.Integer, db.ForeignKey('users.id'))
    is_published = db.Column(db.Boolean, default=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    batches = db.relationship('Batch', backref='course', lazy=True)
    enrollments = db.relationship('Enrollment', backref='course', lazy=True)


class Batch(db.Model):
    __tablename__ = 'batches'
    id = db.Column(db.Integer, primary_key=True)
    course_id = db.Column(db.Integer, db.ForeignKey('courses.id'))
    batch_name = db.Column(db.String(100))
    start_date = db.Column(db.DateTime)
    end_date = db.Column(db.DateTime)
    schedule_time = db.Column(db.String(50))
    max_students = db.Column(db.Integer, default=30)
    current_students = db.Column(db.Integer, default=0)
    status = db.Column(db.String(20), default='upcoming')
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    sessions = db.relationship('LiveSession', backref='batch', lazy=True)
    enrollments = db.relationship('Enrollment', backref='batch', lazy=True)


class LiveSession(db.Model):
    __tablename__ = 'live_sessions'
    id = db.Column(db.Integer, primary_key=True)
    batch_id = db.Column(db.Integer, db.ForeignKey('batches.id'))
    topic = db.Column(db.String(200), nullable=False)
    meeting_link = db.Column(db.String(500))
    meeting_id = db.Column(db.String(100))
    start_time = db.Column(db.DateTime)
    end_time = db.Column(db.DateTime)
    recording_url = db.Column(db.String(500))
    is_recorded = db.Column(db.Boolean, default=False)
    status = db.Column(db.String(20), default='scheduled')
    created_at = db.Column(db.DateTime, default=datetime.utcnow)


class Enrollment(db.Model):
    __tablename__ = 'enrollments'
    id = db.Column(db.Integer, primary_key=True)
    student_id = db.Column(db.Integer, db.ForeignKey('users.id'))
    course_id = db.Column(db.Integer, db.ForeignKey('courses.id'))
    batch_id = db.Column(db.Integer, db.ForeignKey('batches.id'))
    enrollment_date = db.Column(db.DateTime, default=datetime.utcnow)
    payment_status = db.Column(db.String(20), default='pending')
    payment_id = db.Column(db.String(100))
    progress = db.Column(db.Float, default=0.0)
    status = db.Column(db.String(20), default='active')
    certificate_generated = db.Column(db.Boolean, default=False)
    
    student = db.relationship('User', backref='enrollments', lazy=True)


class StudyMaterial(db.Model):
    __tablename__ = 'study_materials'
    id = db.Column(db.Integer, primary_key=True)
    course_id = db.Column(db.Integer, db.ForeignKey('courses.id'))
    trainer_id = db.Column(db.Integer, db.ForeignKey('users.id'))
    title = db.Column(db.String(200), nullable=False)
    description = db.Column(db.Text)
    file_url = db.Column(db.String(500))
    file_name = db.Column(db.String(200))
    uploaded_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    course = db.relationship('Course', backref='materials')


class Assignment(db.Model):
    __tablename__ = 'assignments'
    id = db.Column(db.Integer, primary_key=True)
    course_id = db.Column(db.Integer, db.ForeignKey('courses.id'))
    trainer_id = db.Column(db.Integer, db.ForeignKey('users.id'))
    session_id = db.Column(db.Integer, db.ForeignKey('live_sessions.id'), nullable=True)
    title = db.Column(db.String(200), nullable=False)
    description = db.Column(db.Text)
    instructions = db.Column(db.Text)
    total_marks = db.Column(db.Integer, default=100)
    passing_marks = db.Column(db.Integer, default=40)
    deadline = db.Column(db.DateTime)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    status = db.Column(db.String(20), default='active')
    file_url = db.Column(db.String(500))
    file_name = db.Column(db.String(200))
    
    course = db.relationship('Course', backref='assignments')
    session = db.relationship('LiveSession', backref='assignments')


class Submission(db.Model):
    __tablename__ = 'submissions'
    id = db.Column(db.Integer, primary_key=True)
    student_id = db.Column(db.Integer, db.ForeignKey('users.id'))
    assignment_id = db.Column(db.Integer, db.ForeignKey('assignments.id'))
    file_url = db.Column(db.String(500))
    marks_obtained = db.Column(db.Float, default=0.0)
    feedback = db.Column(db.Text)
    submitted_at = db.Column(db.DateTime, default=datetime.utcnow)
    status = db.Column(db.String(20), default='submitted')
    
    student = db.relationship('User', backref='submissions')
    assignment = db.relationship('Assignment', backref='submission_records')


class AssignmentSubmission(db.Model):
    __tablename__ = 'assignment_submissions'
    id = db.Column(db.Integer, primary_key=True)
    assignment_id = db.Column(db.Integer, db.ForeignKey('assignments.id'))
    student_id = db.Column(db.Integer, db.ForeignKey('users.id'))
    file_url = db.Column(db.String(500))
    file_name = db.Column(db.String(200))
    submitted_at = db.Column(db.DateTime, default=datetime.utcnow)
    marks_obtained = db.Column(db.Float, default=0)
    feedback = db.Column(db.Text)
    status = db.Column(db.String(20), default='submitted')
    
    student = db.relationship('User', backref='assignment_submissions')
    assignment = db.relationship('Assignment', backref='submissions')


class Quiz(db.Model):
    __tablename__ = 'quizzes'
    id = db.Column(db.Integer, primary_key=True)
    course_id = db.Column(db.Integer, db.ForeignKey('courses.id'))
    trainer_id = db.Column(db.Integer, db.ForeignKey('users.id'))
    title = db.Column(db.String(200), nullable=False)
    description = db.Column(db.Text)
    total_marks = db.Column(db.Integer, default=100)
    duration_minutes = db.Column(db.Integer, default=30)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    course = db.relationship('Course', backref='quizzes')
    questions = db.relationship('QuizQuestion', backref='quiz', lazy=True)


class QuizQuestion(db.Model):
    __tablename__ = 'quiz_questions'
    id = db.Column(db.Integer, primary_key=True)
    quiz_id = db.Column(db.Integer, db.ForeignKey('quizzes.id'))
    question = db.Column(db.Text, nullable=False)
    option_a = db.Column(db.String(200))
    option_b = db.Column(db.String(200))
    option_c = db.Column(db.String(200))
    option_d = db.Column(db.String(200))
    correct_answer = db.Column(db.String(10))
    marks = db.Column(db.Integer, default=1)


class Attendance(db.Model):
    __tablename__ = 'attendance'
    id = db.Column(db.Integer, primary_key=True)
    student_id = db.Column(db.Integer, db.ForeignKey('users.id'))
    batch_id = db.Column(db.Integer, db.ForeignKey('batches.id'))
    session_id = db.Column(db.Integer, db.ForeignKey('live_sessions.id'))
    date = db.Column(db.Date, default=datetime.utcnow)
    status = db.Column(db.String(20), default='present')
    marked_by = db.Column(db.Integer, db.ForeignKey('users.id'))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    student = db.relationship('User', foreign_keys=[student_id])
    batch = db.relationship('Batch')
    session = db.relationship('LiveSession') 


class QuizAttempt(db.Model):
    __tablename__ = 'quiz_attempts'
    id = db.Column(db.Integer, primary_key=True)
    quiz_id = db.Column(db.Integer, db.ForeignKey('quizzes.id'))
    student_id = db.Column(db.Integer, db.ForeignKey('users.id'))
    score = db.Column(db.Float, default=0)
    total_questions = db.Column(db.Integer, default=0)
    correct_answers = db.Column(db.Integer, default=0)
    attempted_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    student = db.relationship('User', backref='quiz_attempts')


# ============================================
# CERTIFICATE MODEL - NEW
# ============================================

class Certificate(db.Model):
    __tablename__ = 'certificates'
    
    id = db.Column(db.Integer, primary_key=True)
    student_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    course_id = db.Column(db.Integer, db.ForeignKey('courses.id'), nullable=False)
    enrollment_id = db.Column(db.Integer, db.ForeignKey('enrollments.id'), nullable=False)
    
    certificate_number = db.Column(db.String(50), unique=True, nullable=False)
    issue_date = db.Column(db.DateTime, default=datetime.utcnow)
    expiry_date = db.Column(db.DateTime, nullable=True)
    
    status = db.Column(db.String(20), default='pending')
    
    approved_by = db.Column(db.Integer, db.ForeignKey('users.id'))
    approved_at = db.Column(db.DateTime)
    sent_at = db.Column(db.DateTime)
    sent_by = db.Column(db.Integer, db.ForeignKey('users.id'))
    
    admin_notes = db.Column(db.Text)
    student_notes = db.Column(db.Text)
    
    file_url = db.Column(db.String(500))
    file_name = db.Column(db.String(200))
    
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    student = db.relationship('User', foreign_keys=[student_id], backref='certificates')
    course = db.relationship('Course', backref='certificates')
    enrollment = db.relationship('Enrollment', backref='certificates')
    approver = db.relationship('User', foreign_keys=[approved_by])
    sender = db.relationship('User', foreign_keys=[sent_by])
    
    def generate_certificate_number(self):
        prefix = 'EC'
        year = datetime.now().strftime('%Y')
        random_str = ''.join(random.choices(string.ascii_uppercase + string.digits, k=6))
        return f"{prefix}-{year}-{random_str}"


# ============================================
# TRAINER INTERVIEW SYSTEM - MODELS
# ============================================

class TrainerInterview(db.Model):
    __tablename__ = 'trainer_interviews'
    
    id = db.Column(db.Integer, primary_key=True)
    trainer_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    interviewer_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    
    interview_date = db.Column(db.DateTime, nullable=False)
    interview_mode = db.Column(db.String(20), default='online')
    meeting_link = db.Column(db.String(500))
    location = db.Column(db.String(200))
    duration_minutes = db.Column(db.Integer, default=60)
    
    round_number = db.Column(db.Integer, default=1)
    total_rounds = db.Column(db.Integer, default=1)
    
    status = db.Column(db.String(20), default='scheduled')
    
    panel_members = db.Column(db.Text)
    observer_emails = db.Column(db.Text)
    
    technical_skill_score = db.Column(db.Float)
    communication_score = db.Column(db.Float)
    teaching_ability_score = db.Column(db.Float)
    subject_matter_expertise = db.Column(db.Float)
    problem_solving_score = db.Column(db.Float)
    overall_score = db.Column(db.Float)
    
    strengths = db.Column(db.Text)
    areas_of_improvement = db.Column(db.Text)
    detailed_feedback = db.Column(db.Text)
    interviewer_notes = db.Column(db.Text)
    
    is_selected = db.Column(db.Boolean, default=False)
    selection_comment = db.Column(db.Text)
    rejection_reason = db.Column(db.Text)
    
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    feedback_submitted_at = db.Column(db.DateTime)
    
    trainer = db.relationship('User', foreign_keys=[trainer_id], backref='interviews_received')
    interviewer = db.relationship('User', foreign_keys=[interviewer_id], backref='interviews_conducted')
    
    def get_overall_rating(self):
        if self.overall_score is None:
            return 'Not Rated'
        if self.overall_score >= 9:
            return 'Excellent ⭐'
        elif self.overall_score >= 7:
            return 'Good 👍'
        elif self.overall_score >= 5:
            return 'Average 📊'
        elif self.overall_score >= 3:
            return 'Below Average 📉'
        else:
            return 'Poor ❌'
    
    def get_status_badge(self):
        badges = {
            'scheduled': '<span class="badge bg-warning text-dark">⏳ Scheduled</span>',
            'completed': '<span class="badge bg-success">✅ Completed</span>',
            'cancelled': '<span class="badge bg-danger">❌ Cancelled</span>',
            'rescheduled': '<span class="badge bg-info">🔄 Rescheduled</span>',
            'no_show': '<span class="badge bg-secondary">🚫 No Show</span>'
        }
        return badges.get(self.status, badges['scheduled'])
    
    def to_dict(self):
        return {
            'id': self.id,
            'trainer_id': self.trainer_id,
            'trainer_name': self.trainer.name if self.trainer else 'Unknown',
            'interview_date': self.interview_date.isoformat() if self.interview_date else None,
            'interview_mode': self.interview_mode,
            'status': self.status,
            'overall_score': self.overall_score,
            'is_selected': self.is_selected,
            'created_at': self.created_at.isoformat() if self.created_at else None
        }


class TrainerInterviewFeedback(db.Model):
    __tablename__ = 'trainer_interview_feedback'
    
    id = db.Column(db.Integer, primary_key=True)
    interview_id = db.Column(db.Integer, db.ForeignKey('trainer_interviews.id'), nullable=False)
    round_number = db.Column(db.Integer, default=1)
    
    technical_score = db.Column(db.Float)
    communication_score = db.Column(db.Float)
    teaching_score = db.Column(db.Float)
    subject_expertise = db.Column(db.Float)
    problem_solving = db.Column(db.Float)
    overall_score = db.Column(db.Float)
    
    strengths = db.Column(db.Text)
    weaknesses = db.Column(db.Text)
    feedback = db.Column(db.Text)
    recommendation = db.Column(db.String(50))
    
    is_selected = db.Column(db.Boolean, default=False)
    comments = db.Column(db.Text)
    
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    interview = db.relationship('TrainerInterview', backref='feedback_rounds')


class TrainerInterviewReminder(db.Model):
    __tablename__ = 'trainer_interview_reminders'
    
    id = db.Column(db.Integer, primary_key=True)
    interview_id = db.Column(db.Integer, db.ForeignKey('trainer_interviews.id'), nullable=False)
    reminder_type = db.Column(db.String(50))
    sent_at = db.Column(db.DateTime, default=datetime.utcnow)
    status = db.Column(db.String(20), default='sent')
    
    interview = db.relationship('TrainerInterview', backref='reminders')


@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))


# ============= AUTHENTICATION ROUTES =============

@app.route('/')
def index():
    return render_template('index.html')


@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        name = request.form.get('name')
        email = request.form.get('email')
        password = request.form.get('password')
        role = request.form.get('role')
        qualification = request.form.get('qualification', '')
        expertise = request.form.get('expertise', '')
        phone = request.form.get('phone', '')
        
        existing_user = User.query.filter_by(email=email).first()
        if existing_user:
            flash('Email already registered. Please login.', 'danger')
            return redirect(url_for('login'))
        
        new_user = User(
            name=name,
            email=email,
            role=role,
            is_approved=True if role == 'admin' else False,
            qualification=qualification,
            expertise=expertise,
            phone=phone
        )
        new_user.set_password(password)
        
        db.session.add(new_user)
        db.session.commit()
        
        flash('✅ Registration successful! Please login.', 'success')
        return redirect(url_for('login'))
    
    return render_template('register.html')


@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        email = request.form.get('email')
        password = request.form.get('password')
        
        user = User.query.filter_by(email=email).first()
        
        if user and user.check_password(password):
            if not user.is_active:
                flash('Your account is deactivated. Contact admin.', 'danger')
                return redirect(url_for('login'))
            
            if user.role == 'trainer' and not user.is_approved:
                flash('Your account is pending admin approval.', 'warning')
                return redirect(url_for('login'))
            
            login_user(user, remember=True)
            
            if user.is_admin():
                return redirect(url_for('admin_dashboard'))
            elif user.is_trainer():
                return redirect(url_for('trainer_dashboard'))
            else:
                return redirect(url_for('student_dashboard'))
        else:
            flash('Invalid email or password.', 'danger')
    
    return render_template('login.html')


@app.route('/logout')
@login_required
def logout():
    logout_user()
    flash('Logged out successfully.', 'success')
    return redirect(url_for('index'))


# ============= ADMIN ROUTES =============

@app.route('/admin/dashboard')
@login_required
def admin_dashboard():
    if not current_user.is_admin():
        flash('Access denied.', 'danger')
        return redirect(url_for('index'))
    
    total_users = User.query.filter(User.role != 'admin').count()
    total_trainers = User.query.filter_by(role='trainer').count()
    total_students = User.query.filter_by(role='student').count()
    total_courses = Course.query.count()
    total_batches = Batch.query.count()
    pending_trainers = User.query.filter_by(role='trainer', is_approved=False).count()
    total_enrollments = Enrollment.query.count()
    
    completed_courses = 0
    courses = Course.query.all()
    for course in courses:
        enrollments = Enrollment.query.filter_by(course_id=course.id).all()
        if enrollments:
            avg_progress = sum([e.progress for e in enrollments]) / len(enrollments)
            if avg_progress >= 70:
                completed_courses += 1
    
    trainers = User.query.filter_by(role='trainer', is_approved=True).all()
    trainer_students = {}
    
    for trainer in trainers:
        students = []
        courses = Course.query.filter_by(trainer_id=trainer.id).all()
        for course in courses:
            for enrollment in course.enrollments:
                if enrollment.student and enrollment.student not in students:
                    students.append(enrollment.student)
        trainer_students[trainer.id] = students
    
    return render_template('admin/dashboard.html', 
                         total_users=total_users,
                         total_trainers=total_trainers,
                         total_students=total_students,
                         total_courses=total_courses,
                         total_batches=total_batches,
                         pending_trainers=pending_trainers,
                         total_enrollments=total_enrollments,
                         completed_courses=completed_courses,
                         trainers=trainers,
                         trainer_students=trainer_students)


@app.route('/admin/users')
@login_required
def admin_users():
    if not current_user.is_admin():
        flash('Access denied.', 'danger')
        return redirect(url_for('index'))
    
    users = User.query.filter(User.role != 'admin').order_by(User.id.asc()).all()
    trainers = [u for u in users if u.role == 'trainer']
    students = [u for u in users if u.role == 'student']
    
    pending_count = User.query.filter_by(role='trainer', is_approved=False).count()
    
    return render_template('admin/users.html', 
                         trainers=trainers, 
                         students=students,
                         pending_count=pending_count)


@app.route('/admin/users/<int:user_id>/approve', methods=['POST'])
@login_required
def approve_trainer(user_id):
    if not current_user.is_admin():
        flash('Access denied.', 'danger')
        return redirect(url_for('admin_users'))
    
    user = User.query.get_or_404(user_id)
    user.is_approved = True
    db.session.commit()
    
    flash(f'✅ {user.name} approved successfully!', 'success')
    return redirect(url_for('admin_users'))


@app.route('/admin/users/<int:user_id>/toggle', methods=['POST'])
@login_required
def toggle_user_status(user_id):
    if not current_user.is_admin():
        flash('Access denied.', 'danger')
        return redirect(url_for('admin_users'))
    
    user = User.query.get_or_404(user_id)
    user.is_active = not user.is_active
    db.session.commit()
    
    status = 'activated' if user.is_active else 'deactivated'
    flash(f'✅ {user.name} {status} successfully!', 'success')
    return redirect(url_for('admin_users'))


@app.route('/admin/users/<int:user_id>/delete', methods=['POST'])
@login_required
def delete_user(user_id):
    if not current_user.is_admin():
        flash('Access denied.', 'danger')
        return redirect(url_for('admin_users'))
    
    user = User.query.get_or_404(user_id)
    if user.is_admin():
        flash('❌ Cannot delete admin user!', 'danger')
        return redirect(url_for('admin_users'))
    
    db.session.delete(user)
    db.session.commit()
    
    flash(f'✅ User {user.name} deleted successfully!', 'success')
    return redirect(url_for('admin_users'))


@app.route('/admin/courses')
@login_required
def admin_courses():
    if not current_user.is_admin():
        flash('Access denied.', 'danger')
        return redirect(url_for('index'))
    
    courses = Course.query.all()
    trainers = User.query.filter_by(role='trainer', is_approved=True).all()
    
    trainer_students = {}
    for trainer in trainers:
        students = []
        trainer_courses = Course.query.filter_by(trainer_id=trainer.id).all()
        for course in trainer_courses:
            for enrollment in course.enrollments:
                if enrollment.student not in students:
                    students.append(enrollment.student)
        trainer_students[trainer.id] = students
    
    return render_template('admin/courses.html', 
                         courses=courses, 
                         trainers=trainers,
                         trainer_students=trainer_students)


@app.route('/admin/courses/create', methods=['POST'])
@login_required
def create_course():
    if not current_user.is_admin():
        flash('Access denied.', 'danger')
        return redirect(url_for('admin_dashboard'))
    
    title = request.form.get('title')
    description = request.form.get('description')
    price = float(request.form.get('price', 0))
    category = request.form.get('category')
    trainer_id = request.form.get('trainer_id')
    
    if not description:
        flash('❌ Description is required!', 'danger')
        return redirect(url_for('admin_courses'))
    
    course = Course(
        title=title,
        description=description,
        price=price,
        category=category,
        trainer_id=trainer_id,
        is_published=False
    )
    db.session.add(course)
    db.session.commit()
    
    flash('✅ Course created successfully!', 'success')
    return redirect(url_for('admin_courses'))


@app.route('/admin/courses/<int:course_id>/publish', methods=['POST'])
@login_required
def publish_course(course_id):
    if not current_user.is_admin():
        flash('Access denied.', 'danger')
        return redirect(url_for('admin_courses'))
    
    course = Course.query.get_or_404(course_id)
    course.is_published = not course.is_published
    db.session.commit()
    
    status = 'Published' if course.is_published else 'Unpublished'
    flash(f'✅ Course {status} successfully!', 'success')
    return redirect(url_for('admin_courses'))


@app.route('/admin/courses/<int:course_id>/delete', methods=['POST'])
@login_required
def delete_course(course_id):
    if not current_user.is_admin():
        flash('Access denied.', 'danger')
        return redirect(url_for('admin_courses'))
    
    course = Course.query.get_or_404(course_id)
    db.session.delete(course)
    db.session.commit()
    
    flash('✅ Course deleted successfully!', 'success')
    return redirect(url_for('admin_courses'))


@app.route('/admin/batches')
@login_required
def admin_batches():
    if not current_user.is_admin():
        flash('Access denied.', 'danger')
        return redirect(url_for('index'))
    batches = Batch.query.all()
    courses = Course.query.filter_by(is_published=True).all()
    return render_template('admin/batches.html', batches=batches, courses=courses)


@app.route('/admin/batches/create', methods=['POST'])
@login_required
def create_batch():
    if not current_user.is_admin():
        return jsonify({'error': 'Access denied'}), 403
    
    course_id = request.form.get('course_id')
    batch_name = request.form.get('batch_name')
    start_date = datetime.strptime(request.form.get('start_date'), '%Y-%m-%d')
    end_date = datetime.strptime(request.form.get('end_date'), '%Y-%m-%d')
    schedule_time = request.form.get('schedule_time')
    max_students = int(request.form.get('max_students', 30))
    
    batch = Batch(
        course_id=course_id,
        batch_name=batch_name,
        start_date=start_date,
        end_date=end_date,
        schedule_time=schedule_time,
        max_students=max_students
    )
    db.session.add(batch)
    db.session.commit()
    flash('Batch created successfully!', 'success')
    return redirect(url_for('admin_batches'))


@app.route('/admin/reports')
@login_required
def admin_reports():
    if not current_user.is_admin():
        flash('Access denied.', 'danger')
        return redirect(url_for('index'))
    
    courses = Course.query.all()
    
    course_data = []
    for course in courses:
        enrollments = Enrollment.query.filter_by(course_id=course.id).all()
        
        total_progress = sum([e.progress for e in enrollments]) if enrollments else 0
        avg_progress = round(total_progress / len(enrollments), 1) if enrollments else 0
        
        completed = len([e for e in enrollments if e.progress >= 70])
        
        course_data.append({
            'course': course,
            'total_students': len(enrollments),
            'avg_progress': avg_progress,
            'completed': completed,
            'trainer': User.query.get(course.trainer_id)
        })
    
    total_students = User.query.filter_by(role='student').count()
    total_trainers = User.query.filter_by(role='trainer').count()
    total_courses = Course.query.count()
    total_enrollments = Enrollment.query.count()
    
    return render_template('admin/reports.html',
                         course_data=course_data,
                         total_students=total_students,
                         total_trainers=total_trainers,
                         total_courses=total_courses,
                         total_enrollments=total_enrollments)


@app.route('/admin/courses/<int:course_id>/edit', methods=['GET', 'POST'])
@login_required
def edit_course(course_id):
    if not current_user.is_admin():
        flash('Access denied.', 'danger')
        return redirect(url_for('index'))
    
    course = Course.query.get_or_404(course_id)
    trainers = User.query.filter_by(role='trainer', is_approved=True).all()
    
    if request.method == 'POST':
        title = request.form.get('title')
        description = request.form.get('description')
        price = float(request.form.get('price', 0))
        category = request.form.get('category')
        trainer_id = request.form.get('trainer_id')
        is_published = True if request.form.get('is_published') == 'on' else False
        
        course.title = title
        course.description = description
        course.price = price
        course.category = category
        course.trainer_id = trainer_id
        course.is_published = is_published
        course.updated_at = datetime.now()
        
        db.session.commit()
        flash('✅ Course updated successfully!', 'success')
        return redirect(url_for('admin_courses'))
    
    return render_template('admin/edit_course.html', course=course, trainers=trainers)


@app.route('/admin/batches/<int:batch_id>/edit', methods=['GET', 'POST'])
@login_required
def edit_batch(batch_id):
    if not current_user.is_admin():
        flash('Access denied.', 'danger')
        return redirect(url_for('index'))
    
    batch = Batch.query.get_or_404(batch_id)
    courses = Course.query.filter_by(is_published=True).all()
    
    if request.method == 'POST':
        batch_name = request.form.get('batch_name')
        course_id = request.form.get('course_id')
        start_date_str = request.form.get('start_date')
        end_date_str = request.form.get('end_date')
        schedule_time = request.form.get('schedule_time')
        max_students = int(request.form.get('max_students', 30))
        
        start_date = None
        end_date = None
        
        if start_date_str:
            try:
                start_date = datetime.strptime(start_date_str, '%Y-%m-%d')
            except ValueError:
                flash('❌ Invalid start date format.', 'danger')
                return redirect(url_for('edit_batch', batch_id=batch.id))
        
        if end_date_str:
            try:
                end_date = datetime.strptime(end_date_str, '%Y-%m-%d')
            except ValueError:
                flash('❌ Invalid end date format.', 'danger')
                return redirect(url_for('edit_batch', batch_id=batch.id))
        
        batch.batch_name = batch_name
        batch.course_id = course_id
        batch.start_date = start_date
        batch.end_date = end_date
        batch.schedule_time = schedule_time
        batch.max_students = max_students
        
        db.session.commit()
        flash('✅ Batch updated successfully!', 'success')
        return redirect(url_for('admin_batches'))
    
    return render_template('admin/edit_batch.html', batch=batch, courses=courses)


@app.route('/admin/batches/<int:batch_id>/delete', methods=['POST'])
@login_required
def delete_batch(batch_id):
    if not current_user.is_admin():
        flash('Access denied.', 'danger')
        return redirect(url_for('admin_batches'))
    
    batch = Batch.query.get_or_404(batch_id)
    student_count = len(batch.enrollments) if batch.enrollments else 0
    
    if batch.enrollments:
        for enrollment in batch.enrollments:
            db.session.delete(enrollment)
    
    db.session.delete(batch)
    db.session.commit()
    
    flash(f'✅ Batch "{batch.batch_name}" deleted successfully! ({student_count} students removed)', 'success')
    return redirect(url_for('admin_batches'))


@app.route('/admin/users/<int:user_id>/edit', methods=['GET', 'POST'])
@login_required
def edit_user(user_id):
    if not current_user.is_admin():
        flash('Access denied.', 'danger')
        return redirect(url_for('index'))
    
    user = User.query.get_or_404(user_id)
    
    all_users = User.query.filter(User.role != 'admin').order_by(User.id.asc()).all()
    user_index = 1    
    for i, u in enumerate(all_users, 1):
        if u.id == user_id:
            user_index = i
            break
    
    if user.is_admin() and user.id != current_user.id:
        flash('❌ Cannot edit admin user.', 'danger')
        return redirect(url_for('admin_users'))
    
    if request.method == 'POST':
        name = request.form.get('name')
        email = request.form.get('email')
        phone = request.form.get('phone')
        role = request.form.get('role')
        is_approved = True if request.form.get('is_approved') == 'on' else False
        is_active = True if request.form.get('is_active') == 'on' else False
        
        existing_user = User.query.filter(User.email == email, User.id != user_id).first()
        if existing_user:
            flash('❌ Email already taken by another user.', 'danger')
            return redirect(url_for('edit_user', user_id=user_id))
        
        user.name = name
        user.email = email
        user.phone = phone
        user.role = role
        user.is_approved = is_approved
        user.is_active = is_active
        user.updated_at = datetime.now()
        
        db.session.commit()
        flash('✅ User updated successfully!', 'success')
        return redirect(url_for('admin_users'))
    
    return render_template('admin/edit_user.html', user=user, user_index=user_index)


@app.route('/admin/courses/<int:course_id>/discount', methods=['POST'])
@login_required
def apply_discount(course_id):
    if not current_user.is_admin():
        return jsonify({'error': 'Access denied'}), 403
    
    course = Course.query.get_or_404(course_id)
    
    original_price = course.price
    discount_percent = 20
    discounted_price = original_price * (1 - discount_percent / 100)
    
    if not hasattr(course, 'original_price') or course.original_price is None:
        course.original_price = original_price
    
    course.price = round(discounted_price, 2)
    course.updated_at = datetime.now()
    db.session.commit()
    
    return jsonify({
        'success': True, 
        'message': f'20% discount applied! New price: ₹{course.price}',
        'new_price': course.price,
        'original_price': course.original_price
    })


@app.route('/admin/courses/<int:course_id>/discount-manage', methods=['GET', 'POST'])
@login_required
def discount_manage(course_id):
    if not current_user.is_admin():
        flash('Access denied.', 'danger')
        return redirect(url_for('index'))
    
    course = Course.query.get_or_404(course_id)
    
    if request.method == 'POST':
        discount_percent = float(request.form.get('discount_percent', 0))
        action = request.form.get('action')
        
        if action == 'apply':
            if discount_percent < 0 or discount_percent > 100:
                flash('❌ Discount must be between 0 and 100.', 'danger')
                return redirect(url_for('discount_manage', course_id=course.id))
            
            if not course.original_price or course.original_price == 0:
                course.original_price = course.price
            
            discounted_price = course.original_price * (1 - discount_percent / 100)
            course.price = round(discounted_price, 2)
            course.discount_percent = discount_percent
            course.updated_at = datetime.now()
            db.session.commit()
            
            flash(f'✅ {discount_percent}% discount applied! New price: ₹{course.price}', 'success')
            
        elif action == 'remove':
            if course.original_price:
                course.price = course.original_price
                course.discount_percent = 0
                course.updated_at = datetime.now()
                db.session.commit()
                flash('✅ Discount removed! Original price restored.', 'success')
            else:
                flash('❌ No discount to remove.', 'warning')
        
        return redirect(url_for('discount_manage', course_id=course.id))
    
    return render_template('admin/discount_manage.html', course=course)


@app.route('/admin/courses/<int:course_id>/commission-manage', methods=['GET', 'POST'])
@login_required
def commission_manage(course_id):
    if not current_user.is_admin():
        flash('Access denied.', 'danger')
        return redirect(url_for('index'))
    
    course = Course.query.get_or_404(course_id)
    
    if request.method == 'POST':
        commission_percent = float(request.form.get('commission_percent', 10))
        
        if commission_percent < 0 or commission_percent > 100:
            flash('❌ Commission must be between 0 and 100%.', 'danger')
            return redirect(url_for('commission_manage', course_id=course.id))
        
        course.commission_percent = commission_percent
        course.updated_at = datetime.now()
        db.session.commit()
        
        flash(f'✅ Commission set to {commission_percent}% for {course.title}!', 'success')
        return redirect(url_for('admin_courses'))
    
    return render_template('admin/commission_manage.html', course=course)


@app.route('/admin/trainer-students')
@login_required
def admin_trainer_students():
    if not current_user.is_admin():
        flash('Access denied.', 'danger')
        return redirect(url_for('index'))
    
    trainer_batch_map = {
        'Madhumitha': 'Batch A - Morning',
        'Divyashri': 'Batch B - Afternoon',
        'Arunkumar': 'Batch C - Afternoon',
        'Abirami': 'Batch D - Evening',
        'Thirunila': 'Batch E - Evening',
        'Meera': 'Batch F - Night'
    }
    
    trainers = User.query.filter_by(role='trainer', is_approved=True).all()
    trainer_data = []
    
    for trainer in trainers:
        batch_name = trainer_batch_map.get(trainer.name)
        students = []
        
        if batch_name:
            batch = Batch.query.filter_by(batch_name=batch_name).first()
            if batch:
                enrollments = Enrollment.query.filter_by(batch_id=batch.id).all()
                for enrollment in enrollments:
                    student = User.query.get(enrollment.student_id)
                    if student:
                        students.append(student)
        
        trainer_data.append({
            'trainer': trainer,
            'students': students,
            'total': len(students)
        })
    
    return render_template('admin/trainer_students.html', 
                         trainer_data=trainer_data)


# ============================================
# CERTIFICATE MANAGEMENT - ROUTES
# ============================================

@app.route('/admin/certificates')
@login_required
def admin_certificates():
    if not current_user.is_admin():
        flash('Access denied.', 'danger')
        return redirect(url_for('index'))
    
    certificates = Certificate.query.order_by(Certificate.created_at.desc()).all()
    
    total = Certificate.query.count()
    pending = Certificate.query.filter_by(status='pending').count()
    approved = Certificate.query.filter_by(status='approved').count()
    sent = Certificate.query.filter_by(status='sent').count()
    rejected = Certificate.query.filter_by(status='rejected').count()
    
    return render_template('admin/certificates.html',
                         certificates=certificates,
                         total=total,
                         pending=pending,
                         approved=approved,
                         sent=sent,
                         rejected=rejected)

@app.route('/admin/certificates/<int:cert_id>/approve', methods=['POST'])
@login_required
def admin_approve_certificate(cert_id):
    if not current_user.is_admin():
        flash('Access denied.', 'danger')
        return redirect(url_for('index'))
    
    certificate = Certificate.query.get_or_404(cert_id)
    
    if certificate.status != 'pending':
        flash('This certificate is already processed.', 'warning')
        return redirect(url_for('admin_certificates'))
    
    try:
        from reportlab.pdfgen import canvas
        from reportlab.lib.pagesizes import A4, landscape
        import os
        from datetime import datetime
        
        cert_dir = 'static/certificates'
        os.makedirs(cert_dir, exist_ok=True)
        
        if not certificate.certificate_number:
            certificate.certificate_number = certificate.generate_certificate_number()
        
        filename = f"certificate_{certificate.student_id}_{certificate.course_id}.pdf"
        filepath = os.path.join(cert_dir, filename)
        
        width, height = landscape(A4)
        c = canvas.Canvas(filepath, pagesize=landscape(A4))
        
        # ============================================
        # SIMPLE PROFESSIONAL CERTIFICATE
        # ============================================
        
        # 1. Background - White
        c.setFillColorRGB(1, 1, 1)
        c.rect(0, 0, width, height, fill=1, stroke=0)
        
        # 2. Border - Gold
        c.setStrokeColorRGB(0.78, 0.65, 0.28)
        c.setLineWidth(3)
        c.rect(50, 50, width - 100, height - 100)
        
        # 3. Inner Border - Light Gold
        c.setStrokeColorRGB(0.85, 0.75, 0.45)
        c.setLineWidth(1.5)
        c.rect(60, 60, width - 120, height - 120)
        
        # 4. Certificate Number - Top Right
        c.setFont("Helvetica", 10)
        c.setFillColorRGB(0.4, 0.4, 0.4)
        c.drawRightString(width - 80, height - 80, f"Certificate No: {certificate.certificate_number}")
        
        # 5. Logo - Top Left
        c.setFont("Helvetica-Bold", 18)
        c.setFillColorRGB(0.78, 0.65, 0.28)
        c.drawString(80, height - 80, "EDUCONNECT")
        c.setFont("Helvetica", 10)
        c.setFillColorRGB(0.4, 0.4, 0.4)
        c.drawString(80, height - 100, "HUB")
        
        # 6. Main Title
        c.setFont("Helvetica-Bold", 50)
        c.setFillColorRGB(0.78, 0.65, 0.28)
        c.drawCentredString(width/2, height - 200, "CERTIFICATE")
        
        c.setFont("Helvetica", 18)
        c.setFillColorRGB(0.3, 0.3, 0.3)
        c.drawCentredString(width/2, height - 235, "OF COMPLETION")
        
        # 7. Decorative Line
        c.setStrokeColorRGB(0.78, 0.65, 0.28)
        c.setLineWidth(1)
        c.line(width/2 - 150, height - 250, width/2 + 150, height - 250)
        
        # 8. "This certifies that" - ✅ CORRECT TEXT
        c.setFont("Helvetica", 14)
        c.setFillColorRGB(0.4, 0.4, 0.4)
        c.drawCentredString(width/2, height - 310, "This certifies that")
        
        # 9. Student Name - ✅ BIG AND CLEAR
        c.setFont("Helvetica-Bold", 42)
        c.setFillColorRGB(0.1, 0.1, 0.2)
        c.drawCentredString(width/2, height - 380, certificate.student.name)
        
        # 10. Decorative Line under name
        c.setStrokeColorRGB(0.78, 0.65, 0.28)
        c.setLineWidth(1)
        c.line(width/2 - 180, height - 400, width/2 + 180, height - 400)
        
        # 11. Course Text
        c.setFont("Helvetica", 14)
        c.setFillColorRGB(0.4, 0.4, 0.4)
        c.drawCentredString(width/2, height - 450, "has successfully completed the course")
        
        # 12. Course Name - ✅ CLEAR
        c.setFont("Helvetica-Bold", 30)
        c.setFillColorRGB(0.78, 0.65, 0.28)
        c.drawCentredString(width/2, height - 500, certificate.course.title)
        
        
        
        
        # 16. Bottom Decoration
        c.setStrokeColorRGB(0.78, 0.65, 0.28)
        c.setLineWidth(1)
        c.line(width/2 - 150, 130, width/2 + 150, 130)
        
        c.save()
        
        # Update certificate
        certificate.status = 'approved'
        certificate.approved_by = current_user.id
        certificate.approved_at = datetime.utcnow()
        certificate.file_url = f'/static/certificates/{filename}'
        certificate.file_name = filename
        
        enrollment = certificate.enrollment
        enrollment.certificate_generated = True
        
        db.session.commit()
        
        flash(f'✅ Certificate approved for {certificate.student.name}!', 'success')
        
    except Exception as e:
        db.session.rollback()
        flash(f'❌ Error: {str(e)}', 'danger')
    
    return redirect(url_for('admin_certificates'))

@app.route('/admin/certificates/<int:cert_id>/reject', methods=['POST'])
@login_required
def admin_reject_certificate(cert_id):
    if not current_user.is_admin():
        flash('Access denied.', 'danger')
        return redirect(url_for('index'))
    
    certificate = Certificate.query.get_or_404(cert_id)
    
    if certificate.status != 'pending':
        flash('This certificate is already processed.', 'warning')
        return redirect(url_for('admin_certificates'))
    
    reason = request.form.get('rejection_reason', 'Not specified')
    
    certificate.status = 'rejected'
    certificate.admin_notes = reason
    certificate.updated_at = datetime.utcnow()
    
    db.session.commit()
    
    flash(f'❌ Certificate rejected for {certificate.student.name}', 'warning')
    return redirect(url_for('admin_certificates'))


@app.route('/admin/certificates/<int:cert_id>/send', methods=['POST'])
@login_required
def admin_send_certificate(cert_id):
    if not current_user.is_admin():
        flash('Access denied.', 'danger')
        return redirect(url_for('index'))
    
    certificate = Certificate.query.get_or_404(cert_id)
    
    if certificate.status != 'approved':
        flash('Certificate must be approved first.', 'warning')
        return redirect(url_for('admin_certificates'))
    
    certificate.status = 'sent'
    certificate.sent_by = current_user.id
    certificate.sent_at = datetime.utcnow()
    
    db.session.commit()
    
    flash(f'📨 Certificate sent to {certificate.student.name}!', 'success')
    return redirect(url_for('admin_certificates'))


@app.route('/student/certificates-status')
@login_required
def student_certificates_status():
    if not current_user.is_student():
        flash('Access denied.', 'danger')
        return redirect(url_for('index'))
    
    certificates = Certificate.query.filter_by(student_id=current_user.id).all()
    
    return render_template('student/certificates_status.html', 
                         certificates=certificates)


@app.route('/student/request-certificate/<int:course_id>', methods=['POST'])
@login_required
def student_request_certificate(course_id):
    if not current_user.is_student():
        flash('Access denied.', 'danger')
        return redirect(url_for('index'))
    
    enrollment = Enrollment.query.filter_by(
        student_id=current_user.id,
        course_id=course_id
    ).first()
    
    if not enrollment:
        flash('You are not enrolled in this course.', 'danger')
        return redirect(url_for('student_dashboard'))
    
    if enrollment.progress < 100:
        flash('You must complete 100% of the course to request certificate.', 'warning')
        return redirect(url_for('student_course_detail_view', course_id=course_id))
    
    existing = Certificate.query.filter_by(
        student_id=current_user.id,
        course_id=course_id
    ).first()
    
    if existing:
        if existing.status == 'sent':
            flash('✅ Certificate already sent to you! Check your email.', 'success')
        elif existing.status == 'approved':
            flash('✅ Certificate is approved and ready to download.', 'info')
        elif existing.status == 'pending':
            flash('⏳ Certificate request is pending admin approval.', 'warning')
        else:
            flash('❌ Certificate was rejected. Contact admin for details.', 'danger')
        return redirect(url_for('student_course_detail_view', course_id=course_id))
    
    certificate = Certificate(
        student_id=current_user.id,
        course_id=course_id,
        enrollment_id=enrollment.id,
        status='pending',
        student_notes=request.form.get('notes', '')
    )
    certificate.certificate_number = certificate.generate_certificate_number()
    
    db.session.add(certificate)
    db.session.commit()
    
    flash('✅ Certificate request submitted! Waiting for admin approval.', 'success')
    return redirect(url_for('student_course_detail_view', course_id=course_id))


# ============================================
# TRAINER INTERVIEW SYSTEM - ROUTES (Continued)
# ============================================

def send_interview_email(to_email, subject, template_data):
    """Send professional interview email"""
    try:
        print(f"📧 Email to: {to_email}")
        print(f"📧 Subject: {subject}")
        print(f"📧 Data: {template_data}")
        return True
    except Exception as e:
        print(f"Email error: {e}")
        return False


def get_interview_stats():
    """Get interview statistics for admin dashboard"""
    total = TrainerInterview.query.count()
    scheduled = TrainerInterview.query.filter_by(status='scheduled').count()
    completed = TrainerInterview.query.filter_by(status='completed').count()
    cancelled = TrainerInterview.query.filter_by(status='cancelled').count()
    
    selected = TrainerInterview.query.filter_by(is_selected=True).count()
    rejected = TrainerInterview.query.filter_by(is_selected=False, status='completed').count()
    
    avg_score = db.session.query(db.func.avg(TrainerInterview.overall_score)).scalar() or 0
    
    return {
        'total': total,
        'scheduled': scheduled,
        'completed': completed,
        'cancelled': cancelled,
        'selected': selected,
        'rejected': rejected,
        'avg_score': round(avg_score, 2)
    }


@app.route('/admin/interviews/dashboard')
@login_required
def admin_interview_dashboard():
    if not current_user.is_admin():
        flash('Access denied.', 'danger')
        return redirect(url_for('index'))
    
    stats = get_interview_stats()
    
    recent_interviews = TrainerInterview.query.order_by(
        TrainerInterview.created_at.desc()
    ).limit(10).all()
    
    upcoming = TrainerInterview.query.filter(
        TrainerInterview.interview_date > datetime.utcnow(),
        TrainerInterview.status.in_(['scheduled', 'rescheduled'])
    ).order_by(TrainerInterview.interview_date.asc()).limit(5).all()
    
    return render_template('admin/interview_dashboard.html',
                         stats=stats,
                         recent_interviews=recent_interviews,
                         upcoming=upcoming)


@app.route('/admin/interviews/pending-trainers')
@login_required
def admin_pending_trainers_interviews():
    if not current_user.is_admin():
        flash('Access denied.', 'danger')
        return redirect(url_for('index'))
    
    pending_trainers = User.query.filter(
        User.role == 'trainer',
        User.is_approved == False
    ).all()
    
    trainer_data = []
    for trainer in pending_trainers:
        interview = TrainerInterview.query.filter_by(trainer_id=trainer.id).first()
        trainer_data.append({
            'trainer': trainer,
            'interview': interview,
            'has_interview': interview is not None,
            'status': interview.status if interview else 'no_interview'
        })
    
    return render_template('admin/pending_trainers_interviews.html',
                         trainer_data=trainer_data)


@app.route('/admin/interviews/schedule/<int:trainer_id>', methods=['GET', 'POST'])
@login_required
def admin_interview_schedule(trainer_id):
    if not current_user.is_admin():
        flash('Access denied.', 'danger')
        return redirect(url_for('index'))
    
    trainer = User.query.get_or_404(trainer_id)
    
    if not trainer.is_trainer():
        flash('Invalid trainer.', 'danger')
        return redirect(url_for('admin_pending_trainers_interviews'))
    
    existing_interview = TrainerInterview.query.filter_by(trainer_id=trainer_id).first()
    
    if request.method == 'POST':
        try:
            interview_date = datetime.strptime(
                request.form.get('interview_date'), 
                '%Y-%m-%dT%H:%M'
            )
            interview_mode = request.form.get('interview_mode')
            meeting_link = request.form.get('meeting_link')
            location = request.form.get('location')
            duration = int(request.form.get('duration', 60))
            round_num = int(request.form.get('round_number', 1))
            total_rounds = int(request.form.get('total_rounds', 1))
            panel_members = request.form.get('panel_members', '')
            
            if interview_date < datetime.utcnow():
                flash('❌ Interview date must be in the future.', 'danger')
                return render_template('admin/interview_schedule.html', 
                                     trainer=trainer, 
                                     interview=existing_interview)
            
            if existing_interview:
                existing_interview.interview_date = interview_date
                existing_interview.interview_mode = interview_mode
                existing_interview.meeting_link = meeting_link
                existing_interview.location = location
                existing_interview.duration_minutes = duration
                existing_interview.round_number = round_num
                existing_interview.total_rounds = total_rounds
                existing_interview.panel_members = panel_members
                existing_interview.status = 'scheduled'
                existing_interview.updated_at = datetime.utcnow()
                db.session.commit()
                flash('✅ Interview updated successfully!', 'success')
            else:
                interview = TrainerInterview(
                    trainer_id=trainer_id,
                    interviewer_id=current_user.id,
                    interview_date=interview_date,
                    interview_mode=interview_mode,
                    meeting_link=meeting_link,
                    location=location,
                    duration_minutes=duration,
                    round_number=round_num,
                    total_rounds=total_rounds,
                    panel_members=panel_members,
                    status='scheduled'
                )
                db.session.add(interview)
                db.session.commit()
                flash('✅ Interview scheduled successfully!', 'success')
            
            send_interview_email(
                trainer.email,
                f'Interview Scheduled - Round {round_num}',
                {
                    'title': 'Interview Scheduled',
                    'name': trainer.name,
                    'body': 'Your interview for the trainer position has been scheduled.',
                    'details': f"""
                        <p><strong>Date:</strong> {interview_date.strftime('%B %d, %Y at %I:%M %p')}</p>
                        <p><strong>Mode:</strong> {interview_mode.title()}</p>
                        <p><strong>Duration:</strong> {duration} minutes</p>
                        {f'<p><strong>Meeting Link:</strong> <a href="{meeting_link}">{meeting_link}</a></p>' if meeting_link else ''}
                        {f'<p><strong>Location:</strong> {location}</p>' if location else ''}
                    """
                }
            )
            
            return redirect(url_for('admin_pending_trainers_interviews'))
            
        except Exception as e:
            db.session.rollback()
            flash(f'❌ Error: {str(e)}', 'danger')
    
    return render_template('admin/interview_schedule.html',
                         trainer=trainer,
                         interview=existing_interview)


@app.route('/admin/interviews/feedback/<int:trainer_id>', methods=['GET', 'POST'])
@login_required
def admin_interview_feedback_professional(trainer_id):
    if not current_user.is_admin():
        flash('Access denied.', 'danger')
        return redirect(url_for('index'))
    
    trainer = User.query.get_or_404(trainer_id)
    interview = TrainerInterview.query.filter_by(trainer_id=trainer_id).first()
    
    if not interview:
        flash('❌ No interview found for this trainer.', 'warning')
        return redirect(url_for('admin_pending_trainers_interviews'))
    
    if request.method == 'POST':
        try:
            technical = float(request.form.get('technical_score', 0))
            communication = float(request.form.get('communication_score', 0))
            teaching = float(request.form.get('teaching_score', 0))
            subject = float(request.form.get('subject_score', 0))
            problem = float(request.form.get('problem_score', 0))
            
            scores = [technical, communication, teaching, subject, problem]
            if not all(0 <= s <= 10 for s in scores):
                flash('❌ All scores must be between 0 and 10.', 'danger')
                return render_template('admin/interview_feedback_professional.html',
                                     trainer=trainer, interview=interview)
            
            overall = round(sum(scores) / len(scores), 2)
            
            strengths = request.form.get('strengths')
            improvements = request.form.get('improvements')
            feedback = request.form.get('feedback')
            interviewer_notes = request.form.get('interviewer_notes')
            is_selected = request.form.get('is_selected') == 'on'
            selection_comment = request.form.get('selection_comment')
            rejection_reason = request.form.get('rejection_reason')
            
            interview.technical_skill_score = technical
            interview.communication_score = communication
            interview.teaching_ability_score = teaching
            interview.subject_matter_expertise = subject
            interview.problem_solving_score = problem
            interview.overall_score = overall
            interview.strengths = strengths
            interview.areas_of_improvement = improvements
            interview.detailed_feedback = feedback
            interview.interviewer_notes = interviewer_notes
            interview.is_selected = is_selected
            interview.selection_comment = selection_comment
            interview.rejection_reason = rejection_reason if not is_selected else None
            interview.status = 'completed'
            interview.feedback_submitted_at = datetime.utcnow()
            interview.updated_at = datetime.utcnow()
            
            if is_selected:
                trainer.is_approved = True
                flash(f'✅ Trainer {trainer.name} has been APPROVED!', 'success')
            else:
                trainer.is_approved = False
                flash(f'❌ Trainer {trainer.name} has been REJECTED.', 'warning')
            
            db.session.commit()
            
            if is_selected:
                subject = 'Congratulations! You have been selected as a Trainer!'
                body = f"""
                <p>We are pleased to inform you that you have been selected as a trainer!</p>
                <p><strong>Overall Score:</strong> {overall}/10</p>
                <p><strong>Feedback:</strong> {feedback}</p>
                <p>You will receive onboarding details soon.</p>
                """
            else:
                subject = 'Interview Feedback - Trainer Position'
                body = f"""
                <p>Thank you for your interest in the trainer position.</p>
                <p><strong>Overall Score:</strong> {overall}/10</p>
                <p><strong>Feedback:</strong> {feedback}</p>
                {'<p><strong>Reason:</strong> ' + rejection_reason + '</p>' if rejection_reason else ''}
                <p>We wish you the best in your future endeavors.</p>
                """
            
            send_interview_email(
                trainer.email,
                subject,
                {
                    'title': 'Interview Results',
                    'name': trainer.name,
                    'body': body,
                    'details': f"""
                        <p><strong>Overall Score:</strong> {overall}/10</p>
                        <p><strong>Technical Skills:</strong> {technical}/10</p>
                        <p><strong>Communication:</strong> {communication}/10</p>
                        <p><strong>Teaching Ability:</strong> {teaching}/10</p>
                        <p><strong>Subject Expertise:</strong> {subject}/10</p>
                        <p><strong>Problem Solving:</strong> {problem}/10</p>
                    """
                }
            )
            
            return redirect(url_for('admin_pending_trainers_interviews'))
            
        except Exception as e:
            db.session.rollback()
            flash(f'❌ Error: {str(e)}', 'danger')
    
    return render_template('admin/interview_feedback_professional.html',
                         trainer=trainer,
                         interview=interview)


@app.route('/admin/interviews/export/<status>')
@login_required
def admin_interviews_export(status):
    if not current_user.is_admin():
        flash('Access denied.', 'danger')
        return redirect(url_for('index'))
    
    query = TrainerInterview.query
    if status != 'all':
        query = query.filter_by(status=status)
    
    interviews = query.all()
    
    output = io.StringIO()
    writer = csv.writer(output)
    
    writer.writerow([
        'Trainer Name', 'Trainer Email', 'Interview Date', 'Mode',
        'Status', 'Overall Score', 'Technical', 'Communication',
        'Teaching', 'Subject', 'Problem Solving', 'Selected'
    ])
    
    for interview in interviews:
        trainer = interview.trainer
        writer.writerow([
            trainer.name if trainer else 'Unknown',
            trainer.email if trainer else 'Unknown',
            interview.interview_date.strftime('%Y-%m-%d %H:%M') if interview.interview_date else '',
            interview.interview_mode,
            interview.status,
            interview.overall_score or 0,
            interview.technical_skill_score or 0,
            interview.communication_score or 0,
            interview.teaching_ability_score or 0,
            interview.subject_matter_expertise or 0,
            interview.problem_solving_score or 0,
            'Yes' if interview.is_selected else 'No'
        ])
    
    output.seek(0)
    
    return send_file(
        io.BytesIO(output.getvalue().encode('utf-8')),
        mimetype='text/csv',
        as_attachment=True,
        download_name=f'interviews_{status}_{datetime.utcnow().strftime("%Y%m%d")}.csv'
    )


@app.route('/api/interviews/stats')
@login_required
def api_interview_stats():
    if not current_user.is_admin():
        return jsonify({'error': 'Unauthorized'}), 403
    
    stats = get_interview_stats()
    return jsonify(stats)


@app.route('/api/interviews/upcoming')
@login_required
def api_upcoming_interviews():
    if not current_user.is_admin():
        return jsonify({'error': 'Unauthorized'}), 403
    
    upcoming = TrainerInterview.query.filter(
        TrainerInterview.interview_date > datetime.utcnow(),
        TrainerInterview.status.in_(['scheduled', 'rescheduled'])
    ).order_by(TrainerInterview.interview_date.asc()).limit(10).all()
    
    return jsonify([i.to_dict() for i in upcoming])


# ============= TRAINER ROUTES =============

@app.route('/trainer/dashboard')
@login_required
def trainer_dashboard():
    if not current_user.is_trainer():
        flash('Access denied.', 'danger')
        return redirect(url_for('index'))
    
    courses = Course.query.filter_by(trainer_id=current_user.id).all()
    
    total_students = 0
    for course in courses:
        total_students += len(course.enrollments)
    
    commission_percent = 10
    total_earnings = 0
    course_earnings = {}
    
    for course in courses:
        student_count = len(course.enrollments)
        trainer_share = course.price * (commission_percent / 100)
        course_earnings[course.id] = round(trainer_share * student_count, 2)
        total_earnings += course_earnings[course.id]
    
    live_count = 0
    live_sessions = []
    for course in courses:
        for batch in course.batches:
            for session in batch.sessions:
                if session.status == 'live':
                    live_count += 1
                    live_sessions.append(session)
    
    published_count = len([c for c in courses if c.is_published])
    pending_count = len([c for c in courses if not c.is_published])
    
    course_data = []
    for course in courses:
        batches = Batch.query.filter_by(course_id=course.id).all()
        for batch in batches:
            students = []
            enrollments = Enrollment.query.filter_by(batch_id=batch.id).all()
            for enrollment in enrollments:
                student = User.query.get(enrollment.student_id)
                if student:
                    students.append(student)
            
            course_data.append({
                'course': course,
                'batch': batch,
                'students': students,
                'earnings': course_earnings.get(course.id, 0)
            })
    
    return render_template('trainer/dashboard.html', 
                         courses=courses,
                         course_data=course_data,
                         total_students=total_students,
                         total_earnings=round(total_earnings, 2),
                         course_earnings=course_earnings,
                         commission_percent=commission_percent,
                         live_count=live_count,
                         live_sessions=live_sessions,
                         published_count=published_count,
                         pending_count=pending_count)


@app.route('/trainer/courses/create', methods=['GET', 'POST'])
@login_required
def create_course_trainer():
    if not current_user.is_trainer():
        flash('Access denied.', 'danger')
        return redirect(url_for('index'))
    
    if request.method == 'POST':
        title = request.form.get('title')
        description = request.form.get('description')
        price = float(request.form.get('price', 0))
        category = request.form.get('category')
        duration = int(request.form.get('duration', 10))
        
        course = Course(
            title=title,
            description=description,
            price=price,
            category=category,
            duration=duration,
            trainer_id=current_user.id,
            is_published=False
        )
        db.session.add(course)
        db.session.commit()
        
        flash('✅ Course created! Waiting for admin approval.', 'success')
        return redirect(url_for('trainer_dashboard'))
    
    return render_template('trainer/create_course.html')


@app.route('/trainer/create-live-session', methods=['POST'])
@login_required
def create_live_session():
    if not current_user.is_trainer():
        flash('Access denied.', 'danger')
        return redirect(url_for('index'))
    
    batch_id = request.form.get('batch_id')
    topic = request.form.get('topic')
    
    if not batch_id or not topic:
        flash('Please select a batch and enter a topic.', 'danger')
        return redirect(url_for('trainer_dashboard'))
    
    batch = Batch.query.get_or_404(batch_id)
    course = Course.query.get(batch.course_id)
    
    if course.trainer_id != current_user.id:
        flash('You do not own this course.', 'danger')
        return redirect(url_for('trainer_dashboard'))
    
    session = LiveSession(
        batch_id=batch_id,
        topic=topic,
        start_time=datetime.now(),
        status='scheduled'
    )
    db.session.add(session)
    db.session.commit()
    
    flash('✅ Live session created successfully!', 'success')
    return redirect(url_for('trainer_dashboard'))


@app.route('/trainer/make-session-live/<int:session_id>')
@login_required
def make_session_live(session_id):
    if not current_user.is_trainer():
        flash('Access denied.', 'danger')
        return redirect(url_for('index'))
    
    session = LiveSession.query.get_or_404(session_id)
    batch = Batch.query.get(session.batch_id)
    course = Course.query.get(batch.course_id)
    
    if course.trainer_id != current_user.id:
        flash('You do not own this course.', 'danger')
        return redirect(url_for('trainer_dashboard'))
    
    session.status = 'live'
    session.start_time = datetime.now()
    session.meeting_link = "https://hello.freeconference.com/conf/call/9378368"
    db.session.commit()
    
    flash('✅ Class is now LIVE! Students can join.', 'success')
    return redirect('https://hello.freeconference.com/conf/call/9378368')


@app.route('/trainer/attendance')
@login_required
def trainer_attendance():
    if not current_user.is_trainer():
        flash('Access denied.', 'danger')
        return redirect(url_for('index'))
    
    courses = Course.query.filter_by(trainer_id=current_user.id).all()
    
    course_students = {}
    for course in courses:
        students = []
        for enrollment in course.enrollments:
            if enrollment.student:
                students.append(enrollment.student)
        course_students[course.id] = students
    
    return render_template('trainer/attendance.html', 
                         courses=courses,
                         course_students=course_students,
                         now=datetime.now())


@app.route('/trainer/attendance/mark', methods=['POST'])
@login_required
def mark_attendance():
    if not current_user.is_trainer():
        flash('Access denied.', 'danger')
        return redirect(url_for('index'))
    
    course_id = request.form.get('course_id')
    date_str = request.form.get('date')
    student_ids = request.form.getlist('student_ids[]')
    status = request.form.get('status', 'present')
    
    date = datetime.strptime(date_str, '%Y-%m-%d').date()
    
    batch = Batch.query.filter_by(course_id=course_id).first()
    if not batch:
        flash('❌ No batch found for this course.', 'danger')
        return redirect(url_for('trainer_attendance'))
    
    for student_id in student_ids:
        existing = Attendance.query.filter_by(
            student_id=student_id,
            batch_id=batch.id,
            date=date
        ).first()
        
        if existing:
            existing.status = status
            existing.marked_by = current_user.id
        else:
            attendance = Attendance(
                student_id=student_id,
                batch_id=batch.id,
                date=date,
                status=status,
                marked_by=current_user.id
            )
            db.session.add(attendance)
    
    db.session.commit()
    flash('✅ Attendance marked successfully!', 'success')
    return redirect(url_for('trainer_attendance'))


@app.route('/trainer/attendance/view/<int:course_id>')
@login_required
def trainer_attendance_view(course_id):
    if not current_user.is_trainer():
        flash('Access denied.', 'danger')
        return redirect(url_for('index'))
    
    course = Course.query.get_or_404(course_id)
    batch = Batch.query.filter_by(course_id=course_id).first()
    
    if not batch:
        flash('❌ No batch found for this course.', 'danger')
        return redirect(url_for('trainer_attendance'))
    
    attendance_records = Attendance.query.filter_by(batch_id=batch.id).all()
    
    students = []
    for enrollment in course.enrollments:
        if enrollment.student:
            students.append(enrollment.student)
    
    return render_template('trainer/attendance_view.html', 
                         course=course,
                         students=students,
                         attendance_records=attendance_records)


@app.route('/trainer/materials')
@login_required
def trainer_materials():
    if not current_user.is_trainer():
        flash('Access denied.', 'danger')
        return redirect(url_for('index'))
    
    courses = Course.query.filter_by(trainer_id=current_user.id).all()
    materials = StudyMaterial.query.filter_by(trainer_id=current_user.id).all()
    
    return render_template('trainer/materials.html', 
                         courses=courses, 
                         materials=materials)


@app.route('/trainer/materials/upload', methods=['POST'])
@login_required
def trainer_materials_upload():
    if not current_user.is_trainer():
        flash('Access denied.', 'danger')
        return redirect(url_for('index'))
    
    course_id = request.form.get('course_id')
    title = request.form.get('title')
    description = request.form.get('description')
    file = request.files.get('file')
    
    if not file:
        flash('Please select a file.', 'danger')
        return redirect(url_for('trainer_materials'))
    
    filename = f"{datetime.now().strftime('%Y%m%d%H%M%S')}_{file.filename}"
    filepath = os.path.join('static/uploads/materials', filename)
    os.makedirs(os.path.dirname(filepath), exist_ok=True)
    file.save(filepath)
    
    material = StudyMaterial(
        course_id=course_id,
        trainer_id=current_user.id,
        title=title,
        description=description,
        file_url=f'/static/uploads/materials/{filename}',
        file_name=file.filename
    )
    db.session.add(material)
    db.session.commit()
    
    flash('✅ Material uploaded successfully!', 'success')
    return redirect(url_for('trainer_materials'))


@app.route('/trainer/materials/edit/<int:material_id>', methods=['POST'])
@login_required
def trainer_material_edit(material_id):
    if not current_user.is_trainer():
        flash('Access denied.', 'danger')
        return redirect(url_for('index'))
    
    material = StudyMaterial.query.get_or_404(material_id)
    
    if material.trainer_id != current_user.id:
        flash('You do not own this material.', 'danger')
        return redirect(url_for('trainer_materials'))
    
    title = request.form.get('title')
    description = request.form.get('description')
    course_id = request.form.get('course_id')
    file = request.files.get('file')
    
    material.title = title
    material.description = description
    material.course_id = course_id
    
    if file and file.filename:
        if material.file_url:
            old_file_path = material.file_url.replace('/static/uploads/materials/', '')
            if old_file_path:
                try:
                    os.remove(os.path.join('static/uploads/materials', old_file_path))
                except:
                    pass
        
        filename = f"{datetime.now().strftime('%Y%m%d%H%M%S')}_{file.filename}"
        filepath = os.path.join('static/uploads/materials', filename)
        os.makedirs(os.path.dirname(filepath), exist_ok=True)
        file.save(filepath)
        material.file_url = f'/static/uploads/materials/{filename}'
        material.file_name = file.filename
    
    db.session.commit()
    flash('✅ Material updated successfully!', 'success')
    return redirect(url_for('trainer_materials'))


@app.route('/trainer/materials/<int:material_id>/delete', methods=['POST'])
@login_required
def trainer_material_delete(material_id):
    if not current_user.is_trainer():
        flash('Access denied.', 'danger')
        return redirect(url_for('index'))
    
    material = StudyMaterial.query.get_or_404(material_id)
    
    if material.trainer_id != current_user.id:
        flash('You do not own this material.', 'danger')
        return redirect(url_for('trainer_materials'))
    
    if material.file_url:
        file_path = material.file_url.replace('/static/uploads/materials/', '')
        if file_path:
            try:
                os.remove(os.path.join('static/uploads/materials', file_path))
            except:
                pass
    
    db.session.delete(material)
    db.session.commit()
    
    flash('✅ Material deleted successfully!', 'success')
    return redirect(url_for('trainer_materials'))


@app.route('/trainer/assignments')
@login_required
def trainer_assignments():
    if not current_user.is_trainer():
        flash('Access denied.', 'danger')
        return redirect(url_for('index'))
    
    courses = Course.query.filter_by(trainer_id=current_user.id).all()
    assignments = Assignment.query.filter_by(trainer_id=current_user.id).all()
    
    return render_template('trainer/assignments.html', 
                         courses=courses, 
                         assignments=assignments)


@app.route('/trainer/assignments/create', methods=['GET', 'POST'])
@login_required
def trainer_assignment_create():
    if not current_user.is_trainer():
        flash('Access denied.', 'danger')
        return redirect(url_for('index'))
    
    if request.method == 'POST':
        course_id = request.form.get('course_id')
        title = request.form.get('title')
        description = request.form.get('description')
        total_marks = int(request.form.get('total_marks', 100))
        deadline = datetime.strptime(request.form.get('deadline'), '%Y-%m-%d')
        
        assignment = Assignment(
            course_id=course_id,
            trainer_id=current_user.id,
            title=title,
            description=description,
            total_marks=total_marks,
            deadline=deadline
        )
        db.session.add(assignment)
        db.session.commit()
        flash('✅ Assignment created!', 'success')
        return redirect(url_for('trainer_assignments'))
    
    courses = Course.query.filter_by(trainer_id=current_user.id).all()
    return render_template('trainer/assignment_create.html', courses=courses)


@app.route('/trainer/assignments/<int:assignment_id>/grade')
@login_required
def trainer_assignment_grade(assignment_id):
    if not current_user.is_trainer():
        flash('Access denied.', 'danger')
        return redirect(url_for('index'))
    
    assignment = Assignment.query.get_or_404(assignment_id)
    if assignment.trainer_id != current_user.id:
        flash('Access denied.', 'danger')
        return redirect(url_for('trainer_dashboard'))
    
    submissions = AssignmentSubmission.query.filter_by(assignment_id=assignment_id).all()
    return render_template('trainer/assignment_grade.html', assignment=assignment, submissions=submissions)


@app.route('/trainer/assignments/grade/<int:submission_id>', methods=['POST'])
@login_required
def trainer_submission_grade(submission_id):
    if not current_user.is_trainer():
        return jsonify({'error': 'Access denied'}), 403
    
    submission = AssignmentSubmission.query.get_or_404(submission_id)
    marks = float(request.form.get('marks', 0))
    feedback = request.form.get('feedback', '')
    
    submission.marks_obtained = marks
    submission.feedback = feedback
    submission.status = 'graded'
    db.session.commit()
    
    flash('✅ Marks updated!', 'success')
    return redirect(url_for('trainer_assignment_grade', assignment_id=submission.assignment_id))


@app.route('/trainer/assignments/edit/<int:assignment_id>', methods=['GET', 'POST'])
@login_required
def trainer_assignment_edit(assignment_id):
    if not current_user.is_trainer():
        flash('Access denied.', 'danger')
        return redirect(url_for('index'))
    
    assignment = Assignment.query.get_or_404(assignment_id)
    
    if assignment.trainer_id != current_user.id:
        flash('You do not own this assignment.', 'danger')
        return redirect(url_for('trainer_dashboard'))
    
    courses = Course.query.filter_by(trainer_id=current_user.id).all()
    
    if request.method == 'POST':
        course_id = request.form.get('course_id')
        title = request.form.get('title')
        description = request.form.get('description')
        total_marks = int(request.form.get('total_marks', 100))
        deadline = datetime.strptime(request.form.get('deadline'), '%Y-%m-%d')
        
        assignment.course_id = course_id
        assignment.title = title
        assignment.description = description
        assignment.total_marks = total_marks
        assignment.deadline = deadline
        assignment.updated_at = datetime.now()
        
        db.session.commit()
        flash('✅ Assignment updated successfully!', 'success')
        return redirect(url_for('trainer_assignments'))
    
    return render_template('trainer/assignment_edit.html', 
                         assignment=assignment, 
                         courses=courses)


@app.route('/trainer/assignments/delete/<int:assignment_id>', methods=['POST'])
@login_required
def trainer_assignment_delete(assignment_id):
    if not current_user.is_trainer():
        flash('Access denied.', 'danger')
        return redirect(url_for('index'))
    
    assignment = Assignment.query.get_or_404(assignment_id)
    
    if assignment.trainer_id != current_user.id:
        flash('You do not own this assignment.', 'danger')
        return redirect(url_for('trainer_dashboard'))
    
    submissions = AssignmentSubmission.query.filter_by(assignment_id=assignment.id).all()
    if submissions:
        flash('❌ Cannot delete assignment with submissions!', 'danger')
        return redirect(url_for('trainer_assignments'))
    
    db.session.delete(assignment)
    db.session.commit()
    
    flash('✅ Assignment deleted successfully!', 'success')
    return redirect(url_for('trainer_assignments'))


@app.route('/trainer/quizzes')
@login_required
def trainer_quizzes():
    if not current_user.is_trainer():
        flash('Access denied.', 'danger')
        return redirect(url_for('index'))
    
    courses = Course.query.filter_by(trainer_id=current_user.id).all()
    quizzes = Quiz.query.filter_by(trainer_id=current_user.id).all()
    
    return render_template('trainer/quizzes.html', 
                         courses=courses, 
                         quizzes=quizzes)


@app.route('/trainer/quizzes/create', methods=['GET', 'POST'])
@login_required
def trainer_quiz_create():
    if not current_user.is_trainer():
        flash('Access denied.', 'danger')
        return redirect(url_for('index'))
    
    if request.method == 'POST':
        course_id = request.form.get('course_id')
        title = request.form.get('title')
        description = request.form.get('description')
        total_marks = int(request.form.get('total_marks', 100))
        duration = int(request.form.get('duration', 30))
        
        quiz = Quiz(
            course_id=course_id,
            trainer_id=current_user.id,
            title=title,
            description=description,
            total_marks=total_marks,
            duration_minutes=duration
        )
        db.session.add(quiz)
        db.session.commit()
        
        questions = request.form.getlist('question[]')
        options_a = request.form.getlist('option_a[]')
        options_b = request.form.getlist('option_b[]')
        options_c = request.form.getlist('option_c[]')
        options_d = request.form.getlist('option_d[]')
        answers = request.form.getlist('answer[]')
        
        for i in range(len(questions)):
            if questions[i]:
                q = QuizQuestion(
                    quiz_id=quiz.id,
                    question=questions[i],
                    option_a=options_a[i] if i < len(options_a) else '',
                    option_b=options_b[i] if i < len(options_b) else '',
                    option_c=options_c[i] if i < len(options_c) else '',
                    option_d=options_d[i] if i < len(options_d) else '',
                    correct_answer=answers[i] if i < len(answers) else 'A'
                )
                db.session.add(q)
        
        db.session.commit()
        flash('✅ Quiz created successfully!', 'success')
        return redirect(url_for('trainer_quizzes'))
    
    courses = Course.query.filter_by(trainer_id=current_user.id).all()
    return render_template('trainer/quiz_create.html', courses=courses)


@app.route('/trainer/quizzes/<int:quiz_id>/edit', methods=['GET', 'POST'])
@login_required
def trainer_quiz_edit(quiz_id):
    if not current_user.is_trainer():
        flash('Access denied.', 'danger')
        return redirect(url_for('index'))
    
    quiz = Quiz.query.get_or_404(quiz_id)
    if quiz.trainer_id != current_user.id:
        flash('Access denied.', 'danger')
        return redirect(url_for('trainer_quizzes'))
    
    if request.method == 'POST':
        quiz.title = request.form.get('title')
        quiz.description = request.form.get('description')
        quiz.total_marks = int(request.form.get('total_marks', 100))
        quiz.duration_minutes = int(request.form.get('duration', 30))
        
        QuizQuestion.query.filter_by(quiz_id=quiz.id).delete()
        
        questions = request.form.getlist('question[]')
        options_a = request.form.getlist('option_a[]')
        options_b = request.form.getlist('option_b[]')
        options_c = request.form.getlist('option_c[]')
        options_d = request.form.getlist('option_d[]')
        answers = request.form.getlist('answer[]')
        
        for i in range(len(questions)):
            if questions[i]:
                q = QuizQuestion(
                    quiz_id=quiz.id,
                    question=questions[i],
                    option_a=options_a[i] if i < len(options_a) else '',
                    option_b=options_b[i] if i < len(options_b) else '',
                    option_c=options_c[i] if i < len(options_c) else '',
                    option_d=options_d[i] if i < len(options_d) else '',
                    correct_answer=answers[i] if i < len(answers) else 'A'
                )
                db.session.add(q)
        
        db.session.commit()
        flash('✅ Quiz updated successfully!', 'success')
        return redirect(url_for('trainer_quizzes'))
    
    courses = Course.query.filter_by(trainer_id=current_user.id).all()
    return render_template('trainer/quiz_edit.html', quiz=quiz, courses=courses)


@app.route('/trainer/quizzes/<int:quiz_id>/delete', methods=['POST'])
@login_required
def trainer_quiz_delete(quiz_id):
    if not current_user.is_trainer():
        flash('Access denied.', 'danger')
        return redirect(url_for('index'))
    
    quiz = Quiz.query.get_or_404(quiz_id)
    if quiz.trainer_id != current_user.id:
        flash('Access denied.', 'danger')
        return redirect(url_for('trainer_quizzes'))
    
    QuizQuestion.query.filter_by(quiz_id=quiz.id).delete()
    db.session.delete(quiz)
    db.session.commit()
    
    flash('✅ Quiz deleted successfully!', 'success')
    return redirect(url_for('trainer_quizzes'))


@app.route('/trainer/quizzes/<int:quiz_id>/attempts')
@login_required
def trainer_quiz_attempts(quiz_id):
    if not current_user.is_trainer():
        flash('Access denied.', 'danger')
        return redirect(url_for('index'))
    
    quiz = Quiz.query.get_or_404(quiz_id)
    
    if quiz.trainer_id != current_user.id:
        flash('Access denied.', 'danger')
        return redirect(url_for('trainer_quizzes'))
    
    attempts = QuizAttempt.query.filter_by(quiz_id=quiz_id).all()
    
    return render_template('trainer/quiz_attempts.html', 
                         quiz=quiz, 
                         attempts=attempts)


@app.route('/trainer/marks')
@login_required
def trainer_marks():
    if not current_user.is_trainer():
        flash('Access denied.', 'danger')
        return redirect(url_for('index'))
    
    courses = Course.query.filter_by(trainer_id=current_user.id).all()
    return render_template('trainer/marks.html', courses=courses)


@app.route('/trainer/marks/<int:course_id>')
@login_required
def trainer_marks_view(course_id):
    if not current_user.is_trainer():
        flash('Access denied.', 'danger')
        return redirect(url_for('index'))
    
    course = Course.query.get_or_404(course_id)
    
    if course.trainer_id != current_user.id:
        flash('Access denied.', 'danger')
        return redirect(url_for('trainer_dashboard'))
    
    enrollments = Enrollment.query.filter_by(course_id=course_id).all()
    assignments = Assignment.query.filter_by(course_id=course_id).all()
    quizzes = Quiz.query.filter_by(course_id=course_id).all()
    
    marks_data = []
    
    for enrollment in enrollments:
        student = enrollment.student
        if not student:
            continue
        
        student_marks = {
            'student': student,
            'assignments': {},
            'quiz_scores': {},
            'total': 0
        }
        
        for assignment in assignments:
            submission = AssignmentSubmission.query.filter_by(
                assignment_id=assignment.id,
                student_id=student.id
            ).first()
            
            if submission and submission.status == 'graded':
                marks = submission.marks_obtained
            else:
                marks = '-'
            
            student_marks['assignments'][assignment.id] = marks
            if marks != '-':
                student_marks['total'] += marks
        
        for quiz in quizzes:
            attempt = QuizAttempt.query.filter_by(
                quiz_id=quiz.id,
                student_id=student.id
            ).first()
            
            if attempt:
                score = attempt.score
            else:
                score = '-'
            
            student_marks['quiz_scores'][quiz.id] = score
            if score != '-':
                student_marks['total'] += score
        
        marks_data.append(student_marks)
    
    return render_template('trainer/marks_view.html', 
                         course=course,
                         assignments=assignments,
                         quizzes=quizzes,
                         marks_data=marks_data)


@app.route('/trainer/students')
@login_required
def trainer_students_list():
    if not current_user.is_trainer():
        flash('Access denied.', 'danger')
        return redirect(url_for('index'))
    
    trainer_batch_map = {
        'Madhumitha': 'Batch A - Morning',
        'Divyashri': 'Batch B - Afternoon',
        'Arunkumar': 'Batch C - Afternoon',
        'Abirami': 'Batch D - Evening',
        'Thirunila': 'Batch E - Evening',
        'Meera': 'Batch F - Night'
    }
    
    batch_name = trainer_batch_map.get(current_user.name)
    students_data = []
    
    if batch_name:
        batch = Batch.query.filter_by(batch_name=batch_name).first()
        if batch:
            enrollments = Enrollment.query.filter_by(batch_id=batch.id).all()
            for enrollment in enrollments:
                student = User.query.get(enrollment.student_id)
                if student:
                    course_count = 0
                    course_names = []
                    
                    trainer_courses = Course.query.filter_by(trainer_id=current_user.id).all()
                    for course in trainer_courses:
                        is_enrolled = Enrollment.query.filter_by(
                            student_id=student.id,
                            course_id=course.id
                        ).first()
                        if is_enrolled:
                            course_count += 1
                            course_names.append(course.title)
                    
                    students_data.append({
                        'student': student,
                        'course_count': course_count,
                        'course_names': course_names
                    })
    
    return render_template('trainer/students.html', 
                         students=students_data,
                         total=len(students_data))


# ============= STUDENT ROUTES =============

@app.route('/student/dashboard')
@login_required
def student_dashboard():
    if not current_user.is_student():
        flash('Access denied.', 'danger')
        return redirect(url_for('index'))
    
    enrollments = Enrollment.query.filter_by(student_id=current_user.id).all()
    
    for enrollment in enrollments:
        assignments = Assignment.query.filter_by(course_id=enrollment.course_id).all()
        
        if assignments:
            total_assignments = len(assignments)
            completed_assignments = 0
            
            for assignment in assignments:
                submission = AssignmentSubmission.query.filter_by(
                    assignment_id=assignment.id,
                    student_id=current_user.id
                ).first()
                if submission and submission.status == 'graded':
                    completed_assignments += 1
            
            progress = round((completed_assignments / total_assignments) * 100)
        else:
            progress = 0
        
        enrollment.progress = progress
        
        if enrollment.progress >= 100:
            enrollment.status = "Completed"
        else:
            enrollment.status = "Active"
        
        db.session.add(enrollment)
    
    db.session.commit()
    
    live_sessions = []
    for enrollment in enrollments:
        for batch in enrollment.course.batches:
            for session in batch.sessions:
                if session.status == 'live':
                    live_sessions.append(session)
    
    return render_template('student/dashboard.html', 
                         enrollments=enrollments,
                         live_sessions=live_sessions)


@app.route('/student/course-details')
@login_required
def student_course_details():
    if not current_user.is_student():
        flash('Access denied.', 'danger')
        return redirect(url_for('index'))
    
    enrollments = Enrollment.query.filter_by(student_id=current_user.id).all()
    return render_template('student/courses.html', enrollments=enrollments)


@app.route('/student/course-details/<int:course_id>')
@login_required
def student_course_detail_view(course_id):
    if not current_user.is_student():
        flash('Access denied.', 'danger')
        return redirect(url_for('index'))
    
    course = Course.query.get_or_404(course_id)
    enrollment = Enrollment.query.filter_by(
        student_id=current_user.id,
        course_id=course_id
    ).first()
    
    if not enrollment:
        flash('You are not enrolled in this course.', 'danger')
        return redirect(url_for('student_dashboard'))
    
    materials = StudyMaterial.query.filter_by(course_id=course_id).all()
    assignments = Assignment.query.filter_by(course_id=course_id).all()
    quizzes = Quiz.query.filter_by(course_id=course_id).all()
    
    assignment_submissions = {}
    for assignment in assignments:
        submission = AssignmentSubmission.query.filter_by(
            assignment_id=assignment.id,
            student_id=current_user.id
        ).first()
        if submission:
            assignment_submissions[assignment.id] = submission
    
    quiz_attempts = {}
    for quiz in quizzes:
        attempt = QuizAttempt.query.filter_by(
            quiz_id=quiz.id,
            student_id=current_user.id
        ).first()
        if attempt:
            quiz_attempts[quiz.id] = attempt
    
    return render_template('student/course_detail_view.html', 
                         course=course, 
                         enrollment=enrollment,
                         materials=materials,
                         assignments=assignments,
                         quizzes=quizzes,
                         assignment_submissions=assignment_submissions,
                         quiz_attempts=quiz_attempts)


@app.route('/student/schedule')
@login_required
def student_schedule():
    if not current_user.is_student():
        flash('Access denied.', 'danger')
        return redirect(url_for('index'))
    
    enrollments = Enrollment.query.filter_by(student_id=current_user.id).all()
    
    sessions = []
    for enrollment in enrollments:
        for batch in enrollment.course.batches:
            for session in batch.sessions:
                if session.status in ['scheduled', 'live']:
                    sessions.append({
                        'session': session,
                        'batch': batch,
                        'course': enrollment.course,
                        'schedule_time': batch.schedule_time,
                        'batch_name': batch.batch_name,
                        'status': session.status
                    })
    
    return render_template('student/schedule.html', sessions=sessions)


@app.route('/student/notes')
@login_required
def student_notes():
    if not current_user.is_student():
        flash('Access denied.', 'danger')
        return redirect(url_for('index'))
    
    enrollments = Enrollment.query.filter_by(student_id=current_user.id).all()
    materials = []
    for enrollment in enrollments:
        materials.extend(StudyMaterial.query.filter_by(course_id=enrollment.course_id).all())
    
    return render_template('student/notes.html', materials=materials)


@app.route('/student/notes/download/<int:material_id>')
@login_required
def student_notes_download(material_id):
    if not current_user.is_student():
        flash('Access denied.', 'danger')
        return redirect(url_for('index'))
    
    material = StudyMaterial.query.get_or_404(material_id)
    return redirect(material.file_url)


@app.route('/student/enrollment/<int:enrollment_id>/delete', methods=['POST'])
@login_required
def delete_enrollment(enrollment_id):
    if not current_user.is_student():
        flash('Access denied.', 'danger')
        return redirect(url_for('index'))
    
    enrollment = Enrollment.query.get_or_404(enrollment_id)
    
    if enrollment.student_id != current_user.id:
        flash('Access denied.', 'danger')
        return redirect(url_for('student_dashboard'))
    
    db.session.delete(enrollment)
    db.session.commit()
    
    flash('✅ Course dropped successfully!', 'success')
    return redirect(url_for('student_dashboard'))


@app.route('/student/attendance')
@login_required
def student_attendance():
    if not current_user.is_student():
        flash('Access denied.', 'danger')
        return redirect(url_for('index'))
    
    enrollments = Enrollment.query.filter_by(student_id=current_user.id).all()
    
    attendance_data = []
    for enrollment in enrollments:
        course = enrollment.course
        batch = Batch.query.filter_by(course_id=course.id).first()
        
        if batch:
            records = Attendance.query.filter_by(
                student_id=current_user.id,
                batch_id=batch.id
            ).all()
            
            total = len(records)
            present = len([r for r in records if r.status == 'present'])
            absent = len([r for r in records if r.status == 'absent'])
            late = len([r for r in records if r.status == 'late'])
            
            percentage = round((present / total * 100), 2) if total > 0 else 0
            
            attendance_data.append({
                'course': course,
                'total': total,
                'present': present,
                'absent': absent,
                'late': late,
                'percentage': percentage
            })
    
    return render_template('student/attendance.html', 
                         attendance_data=attendance_data)


@app.route('/student/assignments')
@login_required
def student_assignments():
    if not current_user.is_student():
        flash('Access denied.', 'danger')
        return redirect(url_for('index'))
    
    enrollments = Enrollment.query.filter_by(student_id=current_user.id).all()
    
    assignments = []
    for enrollment in enrollments:
        course_assignments = Assignment.query.filter_by(course_id=enrollment.course_id).all()
        for assignment in course_assignments:
            submitted = AssignmentSubmission.query.filter_by(
                assignment_id=assignment.id,
                student_id=current_user.id
            ).first()
            
            assignments.append({
                'assignment': assignment,
                'submitted': submitted is not None,
                'submission': submitted
            })
    
    return render_template('student/assignments.html', 
                         assignments=assignments,
                         enrollments=len(enrollments))


@app.route('/student/assignments/submit/<int:assignment_id>', methods=['POST'])
@login_required
def student_assignment_submit(assignment_id):
    if not current_user.is_student():
        flash('Access denied.', 'danger')
        return redirect(url_for('index'))
    
    assignment = Assignment.query.get_or_404(assignment_id)
    file = request.files.get('file')
    
    if not file:
        flash('Please select a file.', 'danger')
        return redirect(url_for('student_assignments'))
    
    filename = f"{datetime.now().strftime('%Y%m%d%H%M%S')}_{current_user.id}_{file.filename}"
    filepath = os.path.join('static/uploads/submissions', filename)
    os.makedirs(os.path.dirname(filepath), exist_ok=True)
    file.save(filepath)
    
    submission = AssignmentSubmission(
        assignment_id=assignment_id,
        student_id=current_user.id,
        file_url=f'/static/uploads/submissions/{filename}',
        file_name=file.filename,
        status='submitted'
    )
    db.session.add(submission)
    db.session.commit()
    
    flash('✅ Assignment submitted successfully!', 'success')
    return redirect(url_for('student_assignments'))


@app.route('/student/submission/view/<int:submission_id>')
@login_required
def student_view_submission(submission_id):
    if not current_user.is_student():
        flash('Access denied.', 'danger')
        return redirect(url_for('index'))
    
    submission = AssignmentSubmission.query.get_or_404(submission_id)
    
    if submission.student_id != current_user.id:
        flash('Access denied.', 'danger')
        return redirect(url_for('student_assignments'))
    
    assignment = Assignment.query.get(submission.assignment_id)
    
    return render_template('student/submission_view.html', 
                         submission=submission,
                         assignment=assignment)


@app.route('/student/quizzes')
@login_required
def student_quizzes():
    if not current_user.is_student():
        flash('Access denied.', 'danger')
        return redirect(url_for('index'))
    
    enrollments = Enrollment.query.filter_by(student_id=current_user.id).all()
    quizzes = []
    
    for enrollment in enrollments:
        course_quizzes = Quiz.query.filter_by(course_id=enrollment.course_id).all()
        for quiz in course_quizzes:
            attempted = QuizAttempt.query.filter_by(
                quiz_id=quiz.id,
                student_id=current_user.id
            ).first()
            
            quizzes.append({
                'quiz': quiz,
                'attempted': attempted is not None,
                'score': attempted.score if attempted else None
            })
    
    return render_template('student/quizzes.html', quizzes=quizzes)


@app.route('/student/quizzes/attend/<int:quiz_id>', methods=['GET', 'POST'])
@login_required
def student_quiz_attend(quiz_id):
    if not current_user.is_student():
        flash('Access denied.', 'danger')
        return redirect(url_for('index'))
    
    quiz = Quiz.query.get_or_404(quiz_id)
    
    existing = QuizAttempt.query.filter_by(
        quiz_id=quiz_id,
        student_id=current_user.id
    ).first()
    
    if existing:
        flash('You have already attempted this quiz.', 'warning')
        return redirect(url_for('student_quizzes'))
    
    if request.method == 'POST':
        answers = request.form.getlist('answer[]')
        questions = quiz.questions
        
        correct = 0
        total = len(questions)
        
        for i, question in enumerate(questions):
            if i < len(answers) and answers[i] == question.correct_answer:
                correct += 1
        
        score = round((correct / total) * 100, 2) if total > 0 else 0
        
        attempt = QuizAttempt(
            quiz_id=quiz_id,
            student_id=current_user.id,
            score=score,
            total_questions=total,
            correct_answers=correct
        )
        db.session.add(attempt)
        db.session.commit()
        
        flash(f'✅ Quiz completed! You scored {score}%', 'success')
        return redirect(url_for('student_quizzes'))
    
    return render_template('student/quiz_attend.html', quiz=quiz)


@app.route('/student/marks')
@login_required
def student_marks():
    if not current_user.is_student():
        flash('Access denied.', 'danger')
        return redirect(url_for('index'))
    
    enrollments = Enrollment.query.filter_by(student_id=current_user.id).all()
    
    marks_data = []
    total_obtained = 0
    total_possible = 0
    
    for enrollment in enrollments:
        course = enrollment.course
        assignments = Assignment.query.filter_by(course_id=course.id).all()
        quizzes = Quiz.query.filter_by(course_id=course.id).all()
        
        course_obtained = 0
        course_total = 0
        
        for assignment in assignments:
            course_total += 100
            submission = AssignmentSubmission.query.filter_by(
                assignment_id=assignment.id,
                student_id=current_user.id
            ).first()
            if submission and submission.status == 'graded':
                marks = min(submission.marks_obtained, 100)
                course_obtained += marks
        
        for quiz in quizzes:
            course_total += 100
            attempt = QuizAttempt.query.filter_by(
                quiz_id=quiz.id,
                student_id=current_user.id
            ).first()
            if attempt:
                course_obtained += attempt.score
        
        if course_total == 0:
            course_total = 100
        
        percentage = round((course_obtained / course_total * 100), 2) if course_total > 0 else 0
        
        marks_data.append({
            'course': course,
            'total_marks': course_total,
            'obtained_marks': round(course_obtained, 2),
            'percentage': percentage,
            'has_assignments': len(assignments) > 0 or len(quizzes) > 0,
            'status': 'Needs Improvement' if percentage < 40 else 'Average' if percentage < 60 else 'Good' if percentage < 80 else 'Excellent'
        })
        
        total_obtained += course_obtained
        total_possible += course_total
    
    overall_percentage = round((total_obtained / total_possible * 100), 2) if total_possible > 0 else 0
    
    return render_template('student/marks.html', 
                         marks_data=marks_data,
                         total_obtained=round(total_obtained, 2),
                         total_possible=total_possible,
                         overall_percentage=overall_percentage)


@app.route('/student/certificates')
@login_required
def student_certificates():
    if not current_user.is_student():
        flash('Access denied.', 'danger')
        return redirect(url_for('index'))
    
    enrollments = Enrollment.query.filter_by(student_id=current_user.id).all()
    
    certificates = []
    cert_dir = 'static/certificates'
    
    for enrollment in enrollments:
        cert_filename = f"certificate_{current_user.id}_{enrollment.course.id}.pdf"
        cert_path = os.path.join(cert_dir, cert_filename)
        
        if os.path.exists(cert_path):
            cert_url = f"/static/certificates/{cert_filename}"
            mod_time = os.path.getmtime(cert_path)
            cert_date = datetime.fromtimestamp(mod_time).strftime('%B %d, %Y')
            
            assignments = Assignment.query.filter_by(course_id=enrollment.course_id).all()
            quizzes = Quiz.query.filter_by(course_id=enrollment.course_id).all()
            
            total_items = len(assignments) + len(quizzes)
            completed_items = 0
            
            for assignment in assignments:
                submission = AssignmentSubmission.query.filter_by(
                    assignment_id=assignment.id,
                    student_id=current_user.id
                ).first()
                if submission and submission.status == 'graded':
                    completed_items += 1
            
            for quiz in quizzes:
                attempt = QuizAttempt.query.filter_by(
                    quiz_id=quiz.id,
                    student_id=current_user.id
                ).first()
                if attempt:
                    completed_items += 1
            
            progress = round((completed_items / total_items) * 100) if total_items > 0 else 0
            
            certificates.append({
                'course': enrollment.course,
                'cert_url': cert_url,
                'cert_date': cert_date,
                'progress': progress
            })
    
    return render_template('student/certificates.html', certificates=certificates)


@app.route('/student/certificates/download/<int:enrollment_id>')
@login_required
def student_certificate_download(enrollment_id):
    if not current_user.is_student():
        flash('Access denied.', 'danger')
        return redirect(url_for('index'))
    
    enrollment = Enrollment.query.get_or_404(enrollment_id)
    
    if enrollment.student_id != current_user.id:
        flash('Access denied.', 'danger')
        return redirect(url_for('index'))
    
    from reportlab.pdfgen import canvas
    from reportlab.lib.pagesizes import A4
    
    cert_dir = 'static/certificates'
    os.makedirs(cert_dir, exist_ok=True)
    
    filename = f"certificate_{enrollment.id}_{current_user.id}.pdf"
    filepath = os.path.join(cert_dir, filename)
    
    c = canvas.Canvas(filepath, pagesize=A4)
    
    c.setFont("Helvetica-Bold", 36)
    c.drawCentredString(300, 600, "CERTIFICATE OF COMPLETION")
    
    c.setFont("Helvetica", 20)
    c.drawCentredString(300, 500, "This certifies that")
    
    c.setFont("Helvetica-Bold", 28)
    c.drawCentredString(300, 450, current_user.name)
    
    c.setFont("Helvetica", 18)
    c.drawCentredString(300, 400, "has successfully completed")
    
    c.setFont("Helvetica-Bold", 24)
    c.drawCentredString(300, 350, enrollment.course.title)
    
    c.setFont("Helvetica", 14)
    c.drawCentredString(300, 250, f"Date: {datetime.now().strftime('%B %d, %Y')}")
    
    c.save()
    
    return send_file(filepath, as_attachment=True)


@app.route('/student/enroll/<int:course_id>', methods=['POST'])
@login_required
def enroll_course(course_id):
    if not current_user.is_student():
        return jsonify({'error': 'Access denied'}), 403
    
    course = Course.query.get_or_404(course_id)
    existing = Enrollment.query.filter_by(student_id=current_user.id, course_id=course_id).first()
    if existing:
        return jsonify({'error': 'Already enrolled'}), 400
    
    batch = Batch.query.filter_by(course_id=course_id, status='upcoming').first()
    if not batch:
        return jsonify({'error': 'No batches available for this course'}), 400
    
    enrollment = Enrollment(
        student_id=current_user.id,
        course_id=course_id,
        batch_id=batch.id,
        payment_status='completed',
        status='active'
    )
    batch.current_students += 1
    db.session.add(enrollment)
    db.session.commit()
    return jsonify({'success': True, 'message': 'Successfully enrolled!'})


@app.route('/student/join-live-class/<int:session_id>')
@login_required
def join_live_class(session_id):
    if not current_user.is_student():
        flash('Access denied.', 'danger')
        return redirect(url_for('index'))
    
    session = LiveSession.query.get_or_404(session_id)
    
    enrollment = Enrollment.query.filter_by(
        student_id=current_user.id,
        course_id=session.batch.course_id
    ).first()
    
    if not enrollment:
        flash('You are not enrolled in this course.', 'danger')
        return redirect(url_for('student_dashboard'))
    
    if session.status != 'live':
        flash('This class is not currently live.', 'warning')
        return redirect(url_for('student_dashboard'))
    
    if session.meeting_link:
        return redirect(session.meeting_link)
    else:
        return redirect('https://hello.freeconference.com/conf/call/9378368')


@app.route('/student/courses')
@login_required
def student_courses():
    if not current_user.is_student():
        flash('Access denied.', 'danger')
        return redirect(url_for('index'))
    
    all_courses = Course.query.filter_by(is_published=True).all()
    
    enrolled_course_ids = [e.course_id for e in Enrollment.query.filter_by(student_id=current_user.id).all()]
    
    enrolled_courses = []
    available_courses = []
    
    for course in all_courses:
        if course.id in enrolled_course_ids:
            enrolled_courses.append(course)
        else:
            available_courses.append(course)
    
    categories = {}
    for course in available_courses:
        category = course.category or 'Uncategorized'
        if category not in categories:
            categories[category] = []
        categories[category].append(course)
    
    return render_template('student/courses.html', 
                         enrolled_courses=enrolled_courses,
                         categories=categories,
                         enrolled_course_ids=enrolled_course_ids)


@app.route('/student/edit-session/<int:session_id>', methods=['POST'])
@login_required
def student_edit_session(session_id):
    if not current_user.is_student():
        flash('Access denied.', 'danger')
        return redirect(url_for('index'))
    
    session = LiveSession.query.get_or_404(session_id)
    
    enrollments = Enrollment.query.filter_by(student_id=current_user.id).all()
    enrolled_course_ids = [e.course_id for e in enrollments]
    
    batch = Batch.query.get(session.batch_id)
    if not batch or batch.course_id not in enrolled_course_ids:
        flash('Access denied.', 'danger')
        return redirect(url_for('student_schedule'))
    
    topic = request.form.get('topic')
    meeting_link = request.form.get('meeting_link')
    status = request.form.get('status')
    
    if topic:
        session.topic = topic
    if meeting_link:
        session.meeting_link = meeting_link
    if status:
        session.status = status
    
    db.session.commit()
    flash('✅ Session updated successfully!', 'success')
    return redirect(url_for('student_schedule'))


@app.route('/student/delete-session/<int:session_id>', methods=['POST'])
@login_required
def student_delete_session(session_id):
    if not current_user.is_student():
        flash('Access denied.', 'danger')
        return redirect(url_for('index'))
    
    session = LiveSession.query.get_or_404(session_id)
    
    enrollments = Enrollment.query.filter_by(student_id=current_user.id).all()
    enrolled_course_ids = [e.course_id for e in enrollments]
    
    batch = Batch.query.get(session.batch_id)
    if not batch or batch.course_id not in enrolled_course_ids:
        flash('Access denied.', 'danger')
        return redirect(url_for('student_schedule'))
    
    db.session.delete(session)
    db.session.commit()
    flash('✅ Session deleted successfully!', 'success')
    return redirect(url_for('student_schedule'))


# ============= PROFILE ROUTES =============

@app.route('/student/profile')
@login_required
def student_profile():
    if not current_user.is_student():
        flash('Access denied.', 'danger')
        return redirect(url_for('index'))
    return render_template('student/profile.html', user=current_user)


@app.route('/profile')
@login_required
def profile():
    return render_template('profile.html', user=current_user)


@app.route('/profile/update', methods=['POST'])
@login_required
def update_profile():
    name = request.form.get('name')
    
    if name and name.strip():
        current_user.name = name.strip()
        db.session.commit()
        flash('✅ Profile updated successfully!', 'success')
    else:
        flash('❌ Name cannot be empty.', 'danger')
    
    return redirect(url_for('profile'))


@app.route('/change-password', methods=['GET', 'POST'])
@login_required
def change_password():
    if request.method == 'POST':
        old_password = request.form.get('old_password')
        new_password = request.form.get('new_password')
        confirm_password = request.form.get('confirm_password')
        
        if not current_user.check_password(old_password):
            flash('❌ Current password is incorrect.', 'danger')
            return redirect(url_for('change_password'))
        
        if new_password != confirm_password:
            flash('❌ Passwords do not match.', 'danger')
            return redirect(url_for('change_password'))
        
        if len(new_password) < 6:
            flash('❌ Password must be at least 6 characters.', 'danger')
            return redirect(url_for('change_password'))
        
        current_user.set_password(new_password)
        db.session.commit()
        flash('✅ Password changed successfully!', 'success')
        return redirect(url_for('profile'))
    
    return render_template('change_password.html')


# ============= ERROR HANDLERS =============

@app.errorhandler(404)
def page_not_found(e):
    return render_template('404.html'), 404


@app.errorhandler(500)
def internal_server_error(e):
    return render_template('500.html'), 500


# ============= HELPER FUNCTIONS =============

def update_all_batch_status():
    try:
        today = datetime.now().date()
        batches = Batch.query.all()
        updated_count = 0
        for batch in batches:
            if batch.start_date and batch.end_date:
                old_status = batch.status
                if today < batch.start_date.date():
                    batch.status = 'upcoming'
                elif batch.start_date.date() <= today <= batch.end_date.date():
                    batch.status = 'ongoing'
                else:
                    batch.status = 'completed'
                if old_status != batch.status:
                    updated_count += 1
        db.session.commit()
        if updated_count > 0:
            print(f'✅ Updated {updated_count} batch statuses')
    except Exception as e:
        print(f'⚠️ Error updating batch statuses: {e}')


def create_admin():
    admin = User.query.filter_by(email='admin@educonnect.com').first()
    if not admin:
        admin = User(
            name='System Admin',
            email='admin@educonnect.com',
            role='admin',
            is_approved=True,
            is_active=True
        )
        admin.set_password('admin123')
        db.session.add(admin)
        db.session.commit()
        print('✅ Admin user created: admin@educonnect.com / admin123')
    else:
        print('✅ Admin user already exists')


# ============= RUN APP =============

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
        create_admin()
        update_all_batch_status()
    
    print('🚀 EduConnect Hub is running!')
    print('📍 Visit: http://localhost:5000')
    print('🔑 Admin: admin@educonnect.com / admin123')
    print('🔑 Trainer: trainer@example.com / trainer123')
    print('🔑 Student: student@example.com / student123')
    app.run(debug=True, host='0.0.0.0', port=5000)