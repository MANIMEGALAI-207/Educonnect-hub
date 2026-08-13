from app import app, db, User, Course, Batch, Enrollment
from datetime import datetime, timedelta

def fix_all():
    with app.app_context():
        print("="*60)
        print("🚀 FIXING: ALL TRAINERS & STUDENTS")
        print("="*60)
        
        # ============================================
        # STEP 1: Get or Create Trainers
        # ============================================
        trainers = [
            {'name': 'Madhu Trainer', 'email': 'madhu@trainer.com'},
            {'name': 'Divya Trainer', 'email': 'divya@trainer.com'},
            {'name': 'Arun Trainer', 'email': 'arun@trainer.com'},
            {'name': 'Abirami Trainer', 'email': 'abi@trainer.com'},
            {'name': 'Nila Trainer', 'email': 'nila@trainer.com'}
        ]
        
        trainer_objects = []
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
                print(f'✅ Trainer created: {t["name"]}')
            else:
                print(f'✅ Trainer exists: {t["name"]}')
            trainer_objects.append(trainer)
        
        # ============================================
        # STEP 2: Create Courses for EACH Trainer
        # ============================================
        courses_for_trainers = {
            'madhu@trainer.com': [
                {'title': 'Python Programming Basics', 'price': 499, 'category': 'Programming'},
                {'title': 'Data Science with Python', 'price': 599, 'category': 'Data Science'},
            ],
            'divya@trainer.com': [
                {'title': 'Web Development with HTML & CSS', 'price': 299, 'category': 'Web Development'},
                {'title': 'React JS - Complete Guide', 'price': 699, 'category': 'Frontend Development'},
            ],
            'arun@trainer.com': [
                {'title': 'JavaScript Fundamentals', 'price': 399, 'category': 'Programming'},
                {'title': 'Node.js Backend Development', 'price': 499, 'category': 'Backend Development'},
            ],
            'abi@trainer.com': [
                {'title': 'UI/UX Design Principles', 'price': 349, 'category': 'Design'},
                {'title': 'Figma Masterclass', 'price': 449, 'category': 'Design'},
            ],
            'nila@trainer.com': [
                {'title': 'Machine Learning Basics', 'price': 699, 'category': 'Data Science'},
                {'title': 'Deep Learning Fundamentals', 'price': 799, 'category': 'Data Science'},
            ]
        }
        
        print("\n📚 Creating Courses for each trainer...")
        
        for email, courses in courses_for_trainers.items():
            trainer = User.query.filter_by(email=email).first()
            if not trainer:
                continue
            
            for course_data in courses:
                course = Course.query.filter_by(
                    title=course_data['title'],
                    trainer_id=trainer.id
                ).first()
                
                if not course:
                    course = Course(
                        title=course_data['title'],
                        description=f"Learn {course_data['title']} from expert trainer {trainer.name}",
                        price=course_data['price'],
                        category=course_data['category'],
                        trainer_id=trainer.id,
                        is_published=True
                    )
                    db.session.add(course)
                    db.session.commit()
                    print(f'  ✅ {trainer.name} → {course_data["title"]} (₹{course_data["price"]})')
                else:
                    print(f'  ⏭️ {course_data["title"]} already exists for {trainer.name}')
        
        # ============================================
        # STEP 3: Create Batches for ALL Courses
        # ============================================
        print("\n📅 Creating Batches for all courses...")
        
        all_courses = Course.query.filter_by(is_published=True).all()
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
                print(f'  ✅ Batch created for: {course.title} ({course.trainer.name})')
            else:
                print(f'  ⏭️ Batch exists for: {course.title}')
        
        # ============================================
        # STEP 4: Create or Update Students
        # ============================================
        students = [
            {'name': 'Jaya Student', 'email': 'jaya@student.com'},
            {'name': 'Moni Student', 'email': 'moni@student.com'},
            {'name': 'Nithya Student', 'email': 'nithya@student.com'},
            {'name': 'Surya Student', 'email': 'surya@student.com'},
            {'name': 'Ganesh Student', 'email': 'ganesh@student.com'},
            {'name': 'Priya Student', 'email': 'priya@student.com'},
            {'name': 'Kumar Student', 'email': 'kumar@student.com'},
            {'name': 'Anbu Student', 'email': 'anbu@student.com'},
            {'name': 'Selvi Student', 'email': 'selvi@student.com'},
            {'name': 'Ravi Student', 'email': 'ravi@student.com'}
        ]
        
        print("\n👨‍🎓 Creating Students...")
        student_objects = []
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
                print(f'  ✅ Student created: {s["name"]}')
            else:
                print(f'  ⏭️ Student exists: {s["name"]}')
            student_objects.append(student)
        
        # ============================================
        # STEP 5: Enroll Students in Different Courses
        # ============================================
        print("\n📝 Enrolling Students in Courses...")
        
        all_courses = Course.query.filter_by(is_published=True).all()
        
        # Enroll each student in a different course
        for i, student in enumerate(student_objects):
            if i < len(all_courses):
                course = all_courses[i]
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
                        print(f'  ✅ {student.name} → {course.title} ({course.trainer.name})')
                    else:
                        print(f'  ⏭️ {student.name} already enrolled in {course.title}')
        
        # Also enroll some students in multiple courses
        if len(student_objects) >= 3:
            for i in range(3, len(student_objects)):
                if i < len(all_courses):
                    course = all_courses[i % len(all_courses)]
                    batch = Batch.query.filter_by(course_id=course.id).first()
                    if batch:
                        enrollment = Enrollment.query.filter_by(
                            student_id=student_objects[i].id,
                            course_id=course.id
                        ).first()
                        if not enrollment:
                            enrollment = Enrollment(
                                student_id=student_objects[i].id,
                                course_id=course.id,
                                batch_id=batch.id,
                                payment_status='completed',
                                status='active',
                                progress=0
                            )
                            db.session.add(enrollment)
                            db.session.commit()
                            print(f'  ✅ {student_objects[i].name} → {course.title}')
        
        # ============================================
        # STEP 6: Summary
        # ============================================
        print("\n" + "="*60)
        print("🎉 SETUP COMPLETE!")
        print("="*60)
        
        print("\n📊 SUMMARY:")
        print(f"  👨‍🏫 Trainers: {User.query.filter_by(role='trainer').count()}")
        print(f"  📚 Courses: {Course.query.count()}")
        print(f"  📅 Batches: {Batch.query.count()}")
        print(f"  👨‍🎓 Students: {User.query.filter_by(role='student').count()}")
        print(f"  📝 Enrollments: {Enrollment.query.count()}")
        
        print("\n📋 TRAINERS & THEIR COURSES:")
        for trainer in User.query.filter_by(role='trainer').all():
            courses = Course.query.filter_by(trainer_id=trainer.id).all()
            print(f"  👤 {trainer.name} ({trainer.email})")
            if courses:
                for c in courses:
                    batch_count = Batch.query.filter_by(course_id=c.id).count()
                    print(f"     📚 {c.title} (₹{c.price}) - {batch_count} batch(es)")
            else:
                print(f"     ⚠️ No courses yet")
        
        print("\n🔑 LOGIN CREDENTIALS:")
        print("  👤 Admin: admin@educonnect.com / admin123")
        print("\n  👨‍🏫 Trainers (password: password123):")
        for t in User.query.filter_by(role='trainer').all():
            print(f"     - {t.email}")
        print("\n  👨‍🎓 Students (password: password123):")
        for s in User.query.filter_by(role='student').all():
            print(f"     - {s.email}")
        
        print("\n" + "="*60)
        print("✅ Now run: python app.py")
        print("="*60)

if __name__ == '__main__':
    fix_all()