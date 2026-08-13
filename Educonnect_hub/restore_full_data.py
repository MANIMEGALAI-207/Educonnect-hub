from app import app, db
from app import User, Course, Batch, Enrollment
from datetime import datetime, timedelta

def restore_full():
    with app.app_context():
        print("="*60)
        print("🔄 RESTORING FULL DATA (with Discount & Commission)")
        print("="*60)

        # ============================================
        # 1. ADMIN
        # ============================================
        print("\n👤 Admin: admin@educonnect.com / admin123")

        # ============================================
        # 2. ALL TRAINERS
        # ============================================
        trainers = [
            {'name': 'Madhumitha', 'email': 'madhu@trainer.com', 'phone': '9876598761'},
            {'name': 'Divyashri', 'email': 'divya@trainer.com', 'phone': '8973997743'},
            {'name': 'Arunkumar', 'email': 'arun@trainer.com', 'phone': '8015047743'},
            {'name': 'Abirami', 'email': 'abi@trainer.com', 'phone': '9876987654'},
            {'name': 'Thirunila', 'email': 'nila@trainer.com', 'phone': '8650345211'},
            {'name': 'Meera', 'email': 'meera@trainer.com', 'phone': '8163820361'}
        ]

        print("\n👨‍🏫 Creating Trainers...")
        for t in trainers:
            trainer = User.query.filter_by(email=t['email']).first()
            if not trainer:
                trainer = User(
                    name=t['name'],
                    email=t['email'],
                    role='trainer',
                    phone=t['phone'],
                    is_approved=True,
                    is_active=True
                )
                trainer.set_password('password123')
                db.session.add(trainer)
                db.session.commit()
                print(f"  ✅ {t['name']}")

        # ============================================
        # 3. ALL STUDENTS (24 students)
        # ============================================
        students = [
            # Madhu's Students
            {'name': 'Mithya', 'email': 'mithya@gmail.com'},
            {'name': 'Gayalakshmi', 'email': 'gayalakshmi@gmail.com'},
            {'name': 'Kesha', 'email': 'kesha@gmail.com'},
            {'name': 'Vaishnavi', 'email': 'vaishnavi@gmail.com'},
            # Divya's Students
            {'name': 'Sanjay', 'email': 'sanjay@gmail.com'},
            {'name': 'Praveen', 'email': 'praveen@gmail.com'},
            {'name': 'Mahalakshmi', 'email': 'mahalakshmi@gmail.com'},
            {'name': 'Vicky', 'email': 'vicky@gmail.com'},
            # Arun's Students
            {'name': 'Tejot', 'email': 'tejot@gmail.com'},
            {'name': 'Suchitra', 'email': 'suchitra@gmail.com'},
            {'name': 'Vaishak', 'email': 'vaishak@gmail.com'},
            {'name': 'Nishanth', 'email': 'nishanth@gmail.com'},
            # Abirami's Students
            {'name': 'Deepakshi', 'email': 'deepakshi@gmail.com'},
            {'name': 'Varaphi', 'email': 'varaphi@gmail.com'},
            {'name': 'Dharm', 'email': 'dharm@gmail.com'},
            {'name': 'Dharshini', 'email': 'dharshini@gmail.com'},
            # Nila's Students
            {'name': 'Kalai', 'email': 'kalai@gmail.com'},
            {'name': 'Revathi', 'email': 'revathi@gmail.com'},
            {'name': 'Ganesh', 'email': 'ganesh@gmail.com'},
            {'name': 'Surya', 'email': 'surya@gmail.com'},
            # Meera's Students
            {'name': 'Pavithra', 'email': 'pavithra@gmail.com'},
            {'name': 'Asina', 'email': 'asina@gmail.com'},
            {'name': 'Nithya', 'email': 'nithya@gmail.com'},
            {'name': 'Jayalakshmi', 'email': 'jaya@gmail.com'}
        ]

        print("\n👨‍🎓 Creating Students...")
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
                print(f"  ✅ {s['name']}")

        # ============================================
        # 4. COURSES WITH DISCOUNT & COMMISSION
        # ============================================
        courses_data = {
            'madhu@trainer.com': [
                {'title': 'Python Programming Basics', 'price': 10000, 'category': 'Programming', 'discount': 20, 'commission': 10},
                {'title': 'Data Science with Python', 'price': 15000, 'category': 'Data Science', 'discount': 15, 'commission': 10}
            ],
            'divya@trainer.com': [
                {'title': 'React JS - Complete Guide', 'price': 15000, 'category': 'Frontend Development', 'discount': 10, 'commission': 10},
                {'title': 'Web Development with HTML & CSS', 'price': 10000, 'category': 'Web Development', 'discount': 20, 'commission': 10}
            ],
            'arun@trainer.com': [
                {'title': 'Node.js Backend Development', 'price': 7500, 'category': 'Backend Development', 'discount': 25, 'commission': 15},
                {'title': 'JavaScript Fundamentals', 'price': 7500, 'category': 'Programming', 'discount': 30, 'commission': 10}
            ],
            'abi@trainer.com': [
                {'title': 'Java Programming', 'price': 10000, 'category': 'Programming', 'discount': 15, 'commission': 10},
                {'title': 'UI/UX Design Principles', 'price': 8000, 'category': 'Design', 'discount': 20, 'commission': 10}
            ],
            'nila@trainer.com': [
                {'title': 'Machine Learning Basics', 'price': 25000, 'category': 'Data Science', 'discount': 10, 'commission': 15},
                {'title': 'Deep Learning Fundamentals', 'price': 30000, 'category': 'Data Science', 'discount': 5, 'commission': 15}
            ],
            'meera@trainer.com': [
                {'title': 'JavaScript Fundamentals', 'price': 7500, 'category': 'Fundamentals', 'discount': 20, 'commission': 10},
                {'title': 'React Native Basics', 'price': 9000, 'category': 'Mobile Development', 'discount': 15, 'commission': 10}
            ]
        }

        print("\n📚 Creating Courses with Discount & Commission...")
        for email, courses in courses_data.items():
            trainer = User.query.filter_by(email=email).first()
            if not trainer:
                continue
            for c in courses:
                course = Course.query.filter_by(title=c['title'], trainer_id=trainer.id).first()
                if not course:
                    # Calculate discounted price
                    original_price = c['price']
                    discount_percent = c['discount']
                    discounted_price = original_price * (1 - discount_percent / 100)
                    
                    course = Course(
                        title=c['title'],
                        description=f"Learn {c['title']} from expert trainer {trainer.name}",
                        price=round(discounted_price, 2),
                        original_price=original_price,
                        discount_percent=discount_percent,
                        commission_percent=c['commission'],
                        category=c['category'],
                        trainer_id=trainer.id,
                        is_published=True
                    )
                    db.session.add(course)
                    db.session.commit()
                    print(f"  ✅ {trainer.name} → {c['title']}")
                    print(f"     Original: ₹{original_price} → Discounted: ₹{discounted_price} ({discount_percent}% off)")
                    print(f"     Commission: {c['commission']}%")

        # ============================================
        # 5. BATCHES
        # ============================================
        print("\n📅 Creating Batches...")
        all_courses = Course.query.all()
        for course in all_courses:
            batch = Batch.query.filter_by(course_id=course.id).first()
            if not batch:
                batch = Batch(
                    course_id=course.id,
                    batch_name=f"Batch - {course.title[:20]}",
                    start_date=datetime.now() + timedelta(days=1),
                    end_date=datetime.now() + timedelta(days=30),
                    schedule_time="Mon/Wed/Fri 10:00 AM",
                    max_students=30,
                    status="upcoming"
                )
                db.session.add(batch)
                db.session.commit()
                print(f"  ✅ Batch for: {course.title}")

        # ============================================
        # 6. ENROLL STUDENTS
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
        for email, student_names in student_groups.items():
            trainer = User.query.filter_by(email=email).first()
            if not trainer:
                continue
            course = Course.query.filter_by(trainer_id=trainer.id).first()
            if not course:
                continue
            batch = Batch.query.filter_by(course_id=course.id).first()
            if not batch:
                continue
            for name in student_names:
                student = User.query.filter_by(name=name, role='student').first()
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
        # 7. SUMMARY
        # ============================================
        print("\n" + "="*60)
        print("🎉 ALL DATA RESTORED (with Discount & Commission)")
        print("="*60)
        
        print(f"\n📊 SUMMARY:")
        print(f"  👤 Admin: 1")
        print(f"  👨‍🏫 Trainers: {User.query.filter_by(role='trainer').count()}")
        print(f"  👨‍🎓 Students: {User.query.filter_by(role='student').count()}")
        print(f"  📚 Courses: {Course.query.count()}")
        print(f"  📅 Batches: {Batch.query.count()}")
        print(f"  📝 Enrollments: {Enrollment.query.count()}")

        print("\n📊 COURSES WITH DISCOUNT & COMMISSION:")
        for course in Course.query.all():
            trainer = User.query.get(course.trainer_id)
            print(f"  📚 {course.title}")
            print(f"     Trainer: {trainer.name if trainer else 'N/A'}")
            print(f"     Original Price: ₹{course.original_price}")
            print(f"     Discounted Price: ₹{course.price} ({course.discount_percent}% off)")
            print(f"     Commission: {course.commission_percent}%")
            print("")

        print("\n🔑 LOGIN CREDENTIALS:")
        print("  👤 Admin: admin@educonnect.com / admin123")
        print("\n  👨‍🏫 Trainers (password: password123):")
        for t in User.query.filter_by(role='trainer').all():
            print(f"     - {t.email}")
        print("\n  👨‍🎓 Students (password: password123):")
        for s in User.query.filter_by(role='student').all():
            print(f"     - {s.email}")

        print("\n📌 Now run: python app.py")
        print("="*60)

if __name__ == '__main__':
    restore_full()