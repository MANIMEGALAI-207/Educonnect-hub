import os
import sys
from datetime import datetime, timedelta

sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from app import app, db, User, Course, Batch, Enrollment

def complete_setup():
    with app.app_context():
        print("="*50)
        print("🚀 COMPLETE SETUP STARTED")
        print("="*50)
        
        # STEP 1: Create Tables
        print("\n📊 Creating database tables...")
        db.create_all()
        print("✅ Tables created successfully!")
        
        # STEP 2: Create Admin
        print("\n👤 Creating Admin...")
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
            print('✅ Admin created: admin@educonnect.com / admin123')
        else:
            print('✅ Admin already exists')
        
        # STEP 3: Create Trainers
        print("\n👨‍🏫 Creating Trainers...")
        trainers = [
            {'name': 'Madhu Trainer', 'email': 'madhu@trainer.com'},
            {'name': 'Divya Trainer', 'email': 'divya@trainer.com'},
            {'name': 'Arun Trainer', 'email': 'arun@trainer.com'},
            {'name': 'Abirami Trainer', 'email': 'abi@trainer.com'},
            {'name': 'Nila Trainer', 'email': 'nila@trainer.com'}
        ]
        
        for t in trainers:
            trainer = User.query.filter_by(email=t['email']).first()
            if not trainer:
                trainer = User(
                    name=t['name'],
                    email=t['email'],
                    role='trainer',
                    is_approved=True,
                    is_active=True
                )
                trainer.set_password('password123')
                db.session.add(trainer)
                db.session.commit()
                print(f'✅ {t["name"]} created')
            else:
                print(f'✅ {t["name"]} already exists')
        
        # STEP 4: Create Courses
        print("\n📚 Creating Courses...")
        first_trainer = User.query.filter_by(email='madhu@trainer.com').first()
        
        courses = [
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
        
        for c in courses:
            course = Course.query.filter_by(title=c['title']).first()
            if not course:
                course = Course(
                    title=c['title'],
                    description=c['description'],
                    price=c['price'],
                    category=c['category'],
                    trainer_id=first_trainer.id,
                    is_published=True
                )
                db.session.add(course)
                db.session.commit()
                print(f'✅ {c["title"]} created')
            else:
                print(f'✅ {c["title"]} already exists')
        
        # STEP 5: Create Batches
        print("\n📅 Creating Batches...")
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
        
        # STEP 6: Create Students
        print("\n👨‍🎓 Creating Students...")
        students = [
            {'name': 'Jaya Student', 'email': 'jaya@student.com'},
            {'name': 'Moni Student', 'email': 'moni@student.com'},
            {'name': 'Nithya Student', 'email': 'nithya@student.com'},
            {'name': 'Surya Student', 'email': 'surya@student.com'},
            {'name': 'Ganesh Student', 'email': 'ganesh@student.com'}
        ]
        
        for s in students:
            student = User.query.filter_by(email=s['email']).first()
            if not student:
                student = User(
                    name=s['name'],
                    email=s['email'],
                    role='student',
                    is_approved=True,
                    is_active=True
                )
                student.set_password('password123')
                db.session.add(student)
                db.session.commit()
                print(f'✅ {s["name"]} created')
            else:
                print(f'✅ {s["name"]} already exists')
        
        # STEP 7: Enroll Students
        print("\n📝 Enrolling Students...")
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
                        print(f'✅ {student.name} enrolled in {course.title}')
        
        # STEP 8: Summary
        print("\n" + "="*50)
        print("🎉 SETUP COMPLETE!")
        print("="*50)
        
        print("\n📋 LOGIN CREDENTIALS:")
        print("  👤 Admin: admin@educonnect.com / admin123")
        print("\n  👨‍🏫 Trainers:")
        for t in User.query.filter_by(role='trainer').all():
            print(f"     - {t.email} / password123")
        print("\n  👨‍🎓 Students:")
        for s in User.query.filter_by(role='student').all():
            print(f"     - {s.email} / password123")
        print("\n📚 Available Courses:")
        for c in Course.query.all():
            batch_count = Batch.query.filter_by(course_id=c.id).count()
            print(f"  - {c.title} (₹{c.price}) - {batch_count} batch(es)")
        
        print("\n" + "="*50)
        print("✅ Now run: python app.py")
        print("="*50)

if __name__ == '__main__':
    complete_setup()