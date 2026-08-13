from app import app, db, User, Course, Batch, Enrollment
from datetime import datetime, timedelta

def assign_students():
    with app.app_context():
        print("="*60)
        print("📚 ASSIGNING STUDENTS TO CORRECT TRAINERS")
        print("="*60)
        
        # ============================================
        # STEP 1: Get all trainers by email
        # ============================================
        trainers = {
            'madhu@trainer.com': 'Madhumitha',
            'divya@trainer.com': 'Divyashri',
            'arun@trainer.com': 'Arunkumar',
            'abi@trainer.com': 'Abirami',
            'nila@trainer.com': 'Thirunila',
            'meera@trainer.com': 'Meera'
        }
        
        # ============================================
        # STEP 2: Student lists for each trainer
        # ============================================
        student_list = {
            'madhu@trainer.com': [
                {'name': 'Nithya', 'email': 'nithya@gmail.com'},
                {'name': 'Jayalakshmi', 'email': 'jayalakshmi@gmail.com'},
                {'name': 'Keerthi', 'email': 'keerthi@gmail.com'},
                {'name': 'Vaishnavi', 'email': 'vaishnavi@gmail.com'}
            ],
            'divya@trainer.com': [
                {'name': 'Sanjay', 'email': 'sanjay@gmail.com'},
                {'name': 'Praveen', 'email': 'praveen@gmail.com'},
                {'name': 'Mahalakshmi', 'email': 'mahalakshmi@gmail.com'},
                {'name': 'Vicky', 'email': 'vicky@gmail.com'}
            ],
            'arun@trainer.com': [
                {'name': 'Jenifer', 'email': 'jenifer@gmail.com'},
                {'name': 'Swetha', 'email': 'swetha@gmail.com'},
                {'name': 'Vaisak', 'email': 'vaisak@gmail.com'},
                {'name': 'Nishanth', 'email': 'nishanth@gmail.com'}
            ],
            'abi@trainer.com': [
                {'name': 'Deepakshri', 'email': 'deepakshr@gmail.com'},
                {'name': 'Varshini', 'email': 'varshini@gmail.com'},
                {'name': 'Dharun', 'email': 'dharun@gmail.com'},
                {'name': 'Dharshini', 'email': 'dharshini@gmail.com'}
            ],
            'nila@trainer.com': [
                {'name': 'Kalai', 'email': 'kalai@gmail.com'},
                {'name': 'Revathi', 'email': 'revathi@gmail.com'},
                {'name': 'Ganesh', 'email': 'ganesh@gmail.com'},
                {'name': 'Surya', 'email': 'surya@gmail.com'}
            ],
            'meera@trainer.com': [
                {'name': 'Pavithra', 'email': 'pavithra@gmail.com'},
                {'name': 'Asina', 'email': 'asina@gmail.com'},
                {'name': 'Mydhili', 'email': 'mydhili@gmail.com'},
                {'name': 'Narmatha', 'email': 'narmatha@gmail.com'}
            ]
        }
        
        # ============================================
        # STEP 3: Delete all existing enrollments
        # ============================================
        print("\n🗑️ Deleting all existing enrollments...")
        Enrollment.query.delete()
        db.session.commit()
        print("✅ All enrollments deleted!")
        
        # ============================================
        # STEP 4: Assign students to trainers
        # ============================================
        total_enrolled = 0
        
        for trainer_email, students in student_list.items():
            # Get trainer
            trainer = User.query.filter_by(email=trainer_email).first()
            if not trainer:
                print(f"❌ Trainer not found: {trainer_email}")
                continue
            
            print(f"\n👨‍🏫 {trainer.name} ({trainer_email})")
            
            # Get or create course
            course = Course.query.filter_by(trainer_id=trainer.id).first()
            if not course:
                course = Course(
                    title=f"{trainer.name}'s Course",
                    description=f"Course by {trainer.name}",
                    price=499,
                    category="General",
                    trainer_id=trainer.id,
                    is_published=True
                )
                db.session.add(course)
                db.session.commit()
                print(f"  ✅ Course created")
            
            # Get or create batch
            batch = Batch.query.filter_by(course_id=course.id).first()
            if not batch:
                batch = Batch(
                    course_id=course.id,
                    batch_name=f"Batch - {trainer.name}",
                    start_date=datetime.now() + timedelta(days=1),
                    end_date=datetime.now() + timedelta(days=30),
                    schedule_time="Mon/Wed/Fri 10:00 AM",
                    max_students=30,
                    status="upcoming"
                )
                db.session.add(batch)
                db.session.commit()
                print(f"  ✅ Batch created")
            
            # Enroll students
            for student_data in students:
                # Check if student exists, if not create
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
                    print(f"  ✅ Created student: {student_data['name']}")
                
                # Enroll student
                enrollment = Enrollment(
                    student_id=student.id,
                    course_id=course.id,
                    batch_id=batch.id,
                    payment_status='completed',
                    status='active'
                )
                db.session.add(enrollment)
                total_enrolled += 1
                print(f"  ✅ {student.name} → {trainer.name}")
        
        db.session.commit()
        
        # ============================================
        # STEP 5: Summary
        # ============================================
        print("\n" + "="*60)
        print("🎉 ALL STUDENTS ASSIGNED SUCCESSFULLY!")
        print("="*60)
        
        print("\n📊 SUMMARY:")
        for trainer_email, students in student_list.items():
            trainer = User.query.filter_by(email=trainer_email).first()
            if trainer:
                count = len(students)
                print(f"  {trainer.name}: {count} students")
        
        print(f"\n✅ Total students enrolled: {total_enrolled}")
        print("="*60)
        print("\n✅ Now restart your app: python app.py")
        print("="*60)

if __name__ == '__main__':
    assign_students()