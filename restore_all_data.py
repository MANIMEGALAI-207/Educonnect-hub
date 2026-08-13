from app import app, db
from app import User, Course, Batch, Enrollment, LiveSession
from datetime import datetime, timedelta

def restore_all_data():
    with app.app_context():
        print("="*60)
        print("🔄 RESTORING ALL DATA")
        print("="*60)
        
        # ============================================
        # 1. CREATE ALL TRAINERS
        # ============================================
        trainers = [
            {'name': 'Madhumitha', 'email': 'madhu@trainer.com'},
            {'name': 'Divyashri', 'email': 'divya@trainer.com'},
            {'name': 'Arunkumar', 'email': 'arun@trainer.com'},
            {'name': 'Abirami', 'email': 'abi@trainer.com'},
            {'name': 'Thirunila', 'email': 'nila@trainer.com'},
            {'name': 'Meera', 'email': 'meera@trainer.com'}
        ]
        
        trainer_objects = []
        print("\n👨‍🏫 Creating Trainers...")
        for t in trainers:
            trainer = User.query.filter_by(email=t['email']).first()
            if not trainer:
                trainer = User(
                    name=t['name'],
                    email=t['email'],
                    role='trainer',
                    is_approved=True,
                    is_active=True,
                    phone='9876543210'
                )
                trainer.set_password('password123')
                db.session.add(trainer)
                db.session.commit()
                print(f"  ✅ {t['name']} created")
            else:
                print(f"  ⏭️ {t['name']} already exists")
            trainer_objects.append(trainer)
        
        # ============================================
        # 2. CREATE ALL STUDENTS
        # ============================================
        students_data = [
            {'name': 'Mithya', 'email': 'mithya@gmail.com'},
            {'name': 'Gayalakshmi', 'email': 'gayalakshmi@gmail.com'},
            {'name': 'Kesha', 'email': 'kesha@gmail.com'},
            {'name': 'Vaishnavi', 'email': 'vaishnavi@gmail.com'},
            {'name': 'Sanjay', 'email': 'sanjay@gmail.com'},
            {'name': 'Praveen', 'email': 'praveen@gmail.com'},
            {'name': 'Mahalakshmi', 'email': 'mahalakshmi@gmail.com'},
            {'name': 'Vicky', 'email': 'vicky@gmail.com'},
            {'name': 'Tejot', 'email': 'tejot@gmail.com'},
            {'name': 'Suchitra', 'email': 'suchitra@gmail.com'},
            {'name': 'Vaishak', 'email': 'vaishak@gmail.com'},
            {'name': 'Nishanth', 'email': 'nishanth@gmail.com'},
            {'name': 'Deepakshi', 'email': 'deepakshi@gmail.com'},
            {'name': 'Varaphi', 'email': 'varaphi@gmail.com'},
            {'name': 'Dharm', 'email': 'dharm@gmail.com'},
            {'name': 'Dharshini', 'email': 'dharshini@gmail.com'},
            {'name': 'Kalai', 'email': 'kalai@gmail.com'},
            {'name': 'Revathi', 'email': 'revathi@gmail.com'},
            {'name': 'Ganesh', 'email': 'ganesh@gmail.com'},
            {'name': 'Surya', 'email': 'surya@gmail.com'},
            {'name': 'Pavithra', 'email': 'pavithra@gmail.com'},
            {'name': 'Asina', 'email': 'asina@gmail.com'},
            {'name': 'Nithya', 'email': 'nithya@gmail.com'},
            {'name': 'Jayalakshmi', 'email': 'jaya@gmail.com'}
        ]
        
        student_objects = []
        print("\n👨‍🎓 Creating Students...")
        for s in students_data:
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
                print(f"  ✅ {s['name']} created")
            else:
                print(f"  ⏭️ {s['name']} already exists")
            student_objects.append(student)
        
        # ============================================
        # 3. CREATE COURSES FOR EACH TRAINER
        # ============================================
        courses_data = {
            'madhu@trainer.com': [
                {'title': 'Python Programming Basics', 'price': 10000, 'category': 'Programming'},
                {'title': 'Data Science with Python', 'price': 15000, 'category': 'Data Science'}
            ],
            'divya@trainer.com': [
                {'title': 'React JS - Complete Guide', 'price': 15000, 'category': 'Frontend Development'},
                {'title': 'Web Development with HTML & CSS', 'price': 10000, 'category': 'Web Development'}
            ],
            'arun@trainer.com': [
                {'title': 'Node.js Backend Development', 'price': 7500, 'category': 'Backend Development'},
                {'title': 'JavaScript Fundamentals', 'price': 7500, 'category': 'Programming'}
            ],
            'abi@trainer.com': [
                {'title': 'Java Programming', 'price': 10000, 'category': 'Programming'},
                {'title': 'UI/UX Design', 'price': 8000, 'category': 'Design'}
            ],
            'nila@trainer.com': [
                {'title': 'Machine Learning Basics', 'price': 25000, 'category': 'Data Science'},
                {'title': 'Deep Learning Fundamentals', 'price': 30000, 'category': 'Data Science'}
            ],
            'meera@trainer.com': [
                {'title': 'JavaScript Fundamentals', 'price': 7500, 'category': 'Fundamentals'},
                {'title': 'React Native Basics', 'price': 9000, 'category': 'Mobile Development'}
            ]
        }
        
        print("\n📚 Creating Courses...")
        for trainer_email, courses in courses_data.items():
            trainer = User.query.filter_by(email=trainer_email).first()
            if not trainer:
                continue
            
            for c in courses:
                course = Course.query.filter_by(
                    title=c['title'],
                    trainer_id=trainer.id
                ).first()
                if not course:
                    course = Course(
                        title=c['title'],
                        description=f"Learn {c['title']} from expert trainer {trainer.name}",
                        price=c['price'],
                        category=c['category'],
                        trainer_id=trainer.id,
                        is_published=True
                    )
                    db.session.add(course)
                    db.session.commit()
                    print(f"  ✅ {trainer.name} → {c['title']} (₹{c['price']})")
                else:
                    print(f"  ⏭️ {c['title']} already exists")
        
        # ============================================
        # 4. CREATE BATCHES FOR ALL COURSES
        # ============================================
        print("\n📅 Creating Batches...")
        all_courses = Course.query.all()
        for course in all_courses:
            batch = Batch.query.filter_by(course_id=course.id).first()
            if not batch:
                batch = Batch(
                    course_id=course.id,
                    batch_name=f"Batch A - {course.title[:20]}",
                    start_date=datetime.now() + timedelta(days=1),
                    end_date=datetime.now() + timedelta(days=30),
                    schedule_time="Mon/Wed/Fri 10:00 AM",
                    max_students=30,
                    status="upcoming"
                )
                db.session.add(batch)
                db.session.commit()
                print(f"  ✅ Batch for: {course.title}")
            else:
                print(f"  ⏭️ Batch exists: {course.title}")
        
        # ============================================
        # 5. ENROLL STUDENTS WITH THEIR TRAINERS
        # ============================================
        student_groups = {
            'madhu@trainer.com': ['Mithya', 'Gayalakshmi', 'Kesha', 'Vaishnavi'],
            'divya@trainer.com': ['Sanjay', 'Praveen', 'Mahalakshmi', 'Vicky'],
            'arun@trainer.com': ['Tejot', 'Suchitra', 'Vaishak', 'Nishanth'],
            'abi@trainer.com': ['Deepakshi', 'Varaphi', 'Dharm', 'Dharshini'],
            'nila@trainer.com': ['Kalai', 'Revathi', 'Ganesh', 'Surya'],
            'meera@trainer.com': ['Pavithra', 'Asina', 'Nithya', 'Jayalakshmi']
        }
        
        print("\n📝 Enrolling Students...")
        for trainer_email, student_names in student_groups.items():
            trainer = User.query.filter_by(email=trainer_email).first()
            if not trainer:
                continue
            
            course = Course.query.filter_by(trainer_id=trainer.id).first()
            if not course:
                continue
            
            batch = Batch.query.filter_by(course_id=course.id).first()
            if not batch:
                continue
            
            for student_name in student_names:
                student = User.query.filter_by(name=student_name, role='student').first()
                if student:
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
                            status='active'
                        )
                        db.session.add(enrollment)
                        db.session.commit()
                        print(f"  ✅ {student.name} → {trainer.name}")
        
        # ============================================
        # 6. SUMMARY
        # ============================================
        print("\n" + "="*60)
        print("🎉 DATA RESTORED SUCCESSFULLY!")
        print("="*60)
        print(f"\n📊 SUMMARY:")
        print(f"  👨‍🏫 Trainers: {User.query.filter_by(role='trainer').count()}")
        print(f"  👨‍🎓 Students: {User.query.filter_by(role='student').count()}")
        print(f"  📚 Courses: {Course.query.count()}")
        print(f"  📅 Batches: {Batch.query.count()}")
        print(f"  📝 Enrollments: {Enrollment.query.count()}")
        
        print("\n🔑 LOGIN CREDENTIALS:")
        print("  👤 Admin: admin@educonnect.com / admin123")
        print("\n  👨‍🏫 Trainers (password: password123):")
        for t in User.query.filter_by(role='trainer').all():
            print(f"     - {t.email}")
        print("\n  👨‍🎓 Students (password: password123):")
        for s in User.query.filter_by(role='student').all():
            print(f"     - {s.email}")
        
        print("\n" + "="*60)
        print("📌 Now run: python app.py")
        print("="*60)

if __name__ == '__main__':
    restore_all_data()