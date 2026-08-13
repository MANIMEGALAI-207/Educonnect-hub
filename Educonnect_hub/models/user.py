from flask_sqlalchemy import SQLAlchemy
from flask_login import UserMixin
from datetime import datetime
from werkzeug.security import generate_password_hash, check_password_hash

db = SQLAlchemy()

class User(UserMixin, db.Model):
    __tablename__ = 'users'
    
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(100), unique=True, nullable=False)
    password_hash = db.Column(db.String(200), nullable=False)
    role = db.Column(db.String(20), nullable=False)  # admin, trainer, student
    profile_pic = db.Column(db.String(200), default='default.jpg')
    is_approved = db.Column(db.Boolean, default=False)
    is_active = db.Column(db.Boolean, default=True)
    wallet_balance = db.Column(db.Float, default=0.0)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Trainer-specific fields
    expertise = db.Column(db.String(200))
    qualification = db.Column(db.String(200))
    kyc_document = db.Column(db.String(200))
    
    # Relationships
    courses_taught = db.relationship('Course', backref='trainer', lazy=True)
    enrollments = db.relationship('Enrollment', backref='student', lazy=True)
    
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
    
    def __repr__(self):
        return f'<User {self.email}>'

class Course(db.Model):
    __tablename__ = 'courses'
    
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    description = db.Column(db.Text, nullable=False)
    price = db.Column(db.Float, default=0.0)
    category = db.Column(db.String(100))
    thumbnail = db.Column(db.String(200), default='course_default.jpg')
    syllabus_url = db.Column(db.String(200))
    trainer_id = db.Column(db.Integer, db.ForeignKey('users.id'))
    is_published = db.Column(db.Boolean, default=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships
    batches = db.relationship('Batch', backref='course', lazy=True)
    
    def __repr__(self):
        return f'<Course {self.title}>'

class Batch(db.Model):
    __tablename__ = 'batches'
    
    id = db.Column(db.Integer, primary_key=True)
    course_id = db.Column(db.Integer, db.ForeignKey('courses.id'))
    batch_name = db.Column(db.String(100))
    start_date = db.Column(db.DateTime)
    end_date = db.Column(db.DateTime)
    schedule_time = db.Column(db.String(50))  # e.g., "Mon/Wed/Fri 6:00 PM"
    max_students = db.Column(db.Integer, default=30)
    current_students = db.Column(db.Integer, default=0)
    status = db.Column(db.String(20), default='upcoming')  # upcoming, ongoing, completed
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    # Relationships
    sessions = db.relationship('LiveSession', backref='batch', lazy=True)
    enrollments = db.relationship('Enrollment', backref='batch', lazy=True)
    
    def __repr__(self):
        return f'<Batch {self.batch_name}>'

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
    status = db.Column(db.String(20), default='scheduled')  # scheduled, live, completed
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    # Relationships
    attendance = db.relationship('Attendance', backref='session', lazy=True)
    
    def __repr__(self):
        return f'<LiveSession {self.topic}>'

class Enrollment(db.Model):
    __tablename__ = 'enrollments'
    
    id = db.Column(db.Integer, primary_key=True)
    student_id = db.Column(db.Integer, db.ForeignKey('users.id'))
    course_id = db.Column(db.Integer, db.ForeignKey('courses.id'))
    batch_id = db.Column(db.Integer, db.ForeignKey('batches.id'))
    enrollment_date = db.Column(db.DateTime, default=datetime.utcnow)
    payment_status = db.Column(db.String(20), default='pending')  # pending, completed, refunded
    payment_id = db.Column(db.String(100))
    progress = db.Column(db.Float, default=0.0)  # 0-100
    status = db.Column(db.String(20), default='active')  # active, dropped, completed
    
    def __repr__(self):
        return f'<Enrollment {self.student_id} - {self.course_id}>'

class Attendance(db.Model):
    __tablename__ = 'attendance'
    
    id = db.Column(db.Integer, primary_key=True)
    student_id = db.Column(db.Integer, db.ForeignKey('users.id'))
    session_id = db.Column(db.Integer, db.ForeignKey('live_sessions.id'))
    status = db.Column(db.String(20), default='absent')  # present, absent, late
    join_time = db.Column(db.DateTime)
    leave_time = db.Column(db.DateTime)
    duration_minutes = db.Column(db.Integer, default=0)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    def __repr__(self):
        return f'<Attendance {self.student_id} - {self.session_id}>'

class Assignment(db.Model):
    __tablename__ = 'assignments'
    
    id = db.Column(db.Integer, primary_key=True)
    session_id = db.Column(db.Integer, db.ForeignKey('live_sessions.id'))
    title = db.Column(db.String(200), nullable=False)
    description = db.Column(db.Text)
    total_marks = db.Column(db.Integer, default=100)
    deadline = db.Column(db.DateTime)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    # Relationships
    submissions = db.relationship('Submission', backref='assignment', lazy=True)

class Submission(db.Model):
    __tablename__ = 'submissions'
    
    id = db.Column(db.Integer, primary_key=True)
    student_id = db.Column(db.Integer, db.ForeignKey('users.id'))
    assignment_id = db.Column(db.Integer, db.ForeignKey('assignments.id'))
    file_url = db.Column(db.String(500))
    marks_obtained = db.Column(db.Float, default=0.0)
    feedback = db.Column(db.Text)
    submitted_at = db.Column(db.DateTime, default=datetime.utcnow)
    status = db.Column(db.String(20), default='submitted')  # submitted, graded, returned