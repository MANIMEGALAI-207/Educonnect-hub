import os
import sys
from datetime import datetime, timedelta

# Add current directory to path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from app import app, db, User, Course, Batch, Enrollment

def create_demo_data():
    with app.app_context():
        print("🔄 Creating demo data...")
        
        # ===== CREATE TRAINERS =====
        trainers_data = [
            {'name': 'Madhu Trainer', 'email': 'madhu@trainer.com'},
            {'name': 'Divya Trainer', 'email': 'divya@trainer.com'},
            {'name': 'Arun Trainer', 'email': 'arun@trainer.com'},
            {'name': 'Abirami Trainer', 'email': 'abi@trainer.com'},
            {'name': 'Nila Trainer', 'email': 'nila@trainer.com'}
        ]
        
        for trainer_data in trainers_data:
            trainer = User.query.filter_by(email=trainer_data['email']).first()
            if not trainer:
                trainer = User(
                    name=trainer_data['name'],
                    email=trainer_data['email'],
                    role='trainer',
                    is_approved=True,
                    is_active=True
                )
                trainer.set_password('password123')
                db.session.add(trainer)
                db.session.commit()
                print(f'✅ Trainer created: {trainer_data["name"]}')
            else:
                print(f'✅ Trainer already exists: {trainer_data["name"]}')
        
        # Get first trainer for course creation
        first_trainer = User.query.filter_by(email='madhu@trainer.com').first()
        
        # ===== CREATE COURSES =====
        courses_data = [
            {
                'title': 'Python Programming Basics',
                'description': 'Learn Python from scratch with practical examples. Covers variables, loops, functions, and OOP concepts.',
                'price': 499,
                'category': 'Programming'
            },
            {
                'title': 'Web Development with HTML & CSS',
                'description': 'Build beautiful, responsive websites with HTML5, CSS3, and modern design principles.',
                'price': 299,
                'category': 'Web Development'
            },
            {
                'title': 'JavaScript Fundamentals',
                'description': 'Master JavaScript from basics to advanced concepts. Includes DOM manipulation and real-world projects.',
                'price': 399,
                'category': 'Programming'
            },
            {
                'title': 'Data Science with Python',
                'description': 'Learn data analysis, visualization, and machine learning with Python libraries.',
                'price': 599,
                'category': 'Data Science'
            },
            {
                'title': 'React JS - Complete Guide',
                'description': 'Build modern web applications with React JS. Learn components, hooks, and state management.',
                'price': 699,
                'category': 'Frontend Development'
            }
        ]
        
        for course_data in courses_data:
            course = Course.query.filter_by(title=course_data['title']).first()
            if not course:
                course = Course(
                    title=course_data['title'],
                    description=course_data['description'],
                    price=course_data['price'],
                    category=course_data['category'],
                    trainer_id=first_trainer.id,
                    is_published=True
                )
                db.session.add(course)
                db.session.commit()
                print(f'✅ Course created: {course_data["title"]}')
            else:
                print(f'✅ Course already exists: {course_data["title"]}')
        
        # ===== CREATE BATCHES =====
        all_courses = Course.query.all()
        for course in all_courses:
            batch = Batch.query.filter_by(course_id=course.id).first()
            if not batch:
                batch = Batch(
                    course_id=course.id,
                    batch_name=f'Batch - {course.title[:20]}',
                    start_date=datetime.now() + timedelta(days=1),
                    end_date=datetime.now() + timedelta(days=30),
                    schedule_time='Mon/Wed/Fri 10:00 AM',
                    max_students=30,
                    status='upcoming'
                )
                db.session.add(batch)
                db.session.commit()
                print(f'✅ Batch created for: {course.title}')
            else:
                print(f'✅ Batch exists for: {course.title}')
        
        # ===== CREATE STUDENTS =====
        students_data = [
            {'name': 'Jaya Student', 'email': 'jaya@student.com'},
            {'name': 'Moni Student', 'email': 'moni@student.com'},
            {'name': 'Nithya Student', 'email': 'nithya@student.com'},
            {'name': 'Surya Student', 'email': 'surya@student.com'},
            {'name': 'Ganesh Student', 'email': 'ganesh@student.com'}
        ]
        
        for student_data in students_data:
            student = User.query.filter_by(email=student_data['email']).first()
            if not student:
                student = User(
                    name=student_data['name'],
                    email=student_data['email'],
                    role='student',
                    is_approved=True,
                    is_active=True
                )
                student.set_password('password123')
                db.session.add(student)
                db.session.commit()
                print(f'✅ Student created: {student_data["name"]}')
            else:
                print(f'✅ Student already exists: {student_data["name"]}')
        
        # ===== ENROLL STUDENTS IN COURSES =====
        students = User.query.filter_by(role='student').all()
        courses = Course.query.all()
        
        for i, student in enumerate(students):
            if i < len(courses):
                course = courses[i]
                batch = Batch.query.filter_by(course_id=course.id).first()
                if batch:
                    enrollment = Enrollment.query.filter_by(
                        student_id=student.id,
                        course_id=course.id
                    ).first()
                    if not enrollment:
                        enrollment = Enrollment(
                            student_id=student.id,
                            course_id=course.id,
                            batch_id=batch.id,
                            payment_status='completed',
                            status='active',
                            progress=0
                        )
                        db.session.add(enrollment)
                        db.session.commit()
                        print(f'✅ {student.name} enrolled in: {course.title}')
        
        # ===== PRINT SUMMARY =====
        print('\n' + '='*50)
        print('🎉 ALL SETUP COMPLETE!')
        print('='*50)
        
        print('\n📋 LOGIN CREDENTIALS:')
        print('  👤 Admin: admin@educonnect.com / admin123')
        print('\n  👨‍🏫 Trainers:')
        for t in User.query.filter_by(role='trainer').all():
            print(f'     - {t.email} / password123')
        
        print('\n  👨‍🎓 Students:')
        for s in User.query.filter_by(role='student').all():
            print(f'     - {s.email} / password123')
        
        print('\n📚 AVAILABLE COURSES:')
        for c in Course.query.all():
            batch_count = Batch.query.filter_by(course_id=c.id).count()
            print(f'  - {c.title} (₹{c.price}) - {batch_count} batch(es)')
        
        print('\n' + '='*50)
        print('✅ Done! Now run: python app.py')
        print('='*50)

if __name__ == '__main__':
    create_demo_data()