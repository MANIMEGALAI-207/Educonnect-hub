from app import app, db, User, Course, Batch, Enrollment
from datetime import datetime, timedelta

def assign_correct_students():
    with app.app_context():
        print("="*60)
        print("📚 ASSIGNING STUDENTS TO CORRECT TRAINERS")
        print("="*60)
        
        # ============================================
        # STUDENT LIST AS PER YOUR IMAGE
        # ============================================
        trainer_students = {
            'madhu@trainer.com': [
                'Nithya', 'Jayalakshmi', 'Keerthi', 'Vaishnavi'
            ],
            'divya@trainer.com': [
                'Sanjay', 'Praveen', 'Mahalakshmi', 'Vicky'
            ],
            'arun@trainer.com': [
                'Jenifer', 'Swetha', 'Vaisak', 'Nishanth'
            ],
            'abi@trainer.com': [
                'Deepakshri', 'Varshini', 'Dharun', 'Dharshini'
            ],
            'nila@trainer.com': [
                'Kalai', 'Revathi', 'Ganesh', 'Surya'
            ],
            'meera@trainer.com': [
                'Pavithra', 'Asina', 'Mydhili', 'Narmatha'
            ]
        }
        
        # ============================================
        # DELETE ALL EXISTING ENROLLMENTS
        # ============================================
        print("\n🗑️ Deleting all existing enrollments...")
        Enrollment.query.delete()
        db.session.commit()
        print("✅ All enrollments deleted!")
        
        # ============================================
        # ASSIGN STUDENTS TO TRAINERS
        # ============================================
        total_enrolled = 0
        
        for trainer_email, student_names in trainer_students.items():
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
            
            # Assign students
            for student_name in student_names:
                # Find student by name (case insensitive)
                student = User.query.filter(
                    User.name.ilike(f'%{student_name}%'),
                    User.role == 'student'
                ).first()
                
                if not student:
                    print(f"  ❌ Student not found: {student_name}")
                    continue
                
                # Check if already enrolled
                existing = Enrollment.query.filter_by(
                    student_id=student.id,
                    course_id=course.id
                ).first()
                
                if not existing:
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
                else:
                    print(f"  ⏭️ {student.name} already enrolled")
        
        db.session.commit()
        
        # ============================================
        # SUMMARY
        # ============================================
        print("\n" + "="*60)
        print("🎉 ALL STUDENTS ASSIGNED SUCCESSFULLY!")
        print("="*60)
        
        print("\n📊 FINAL SUMMARY:")
        for trainer_email, student_names in trainer_students.items():
            trainer = User.query.filter_by(email=trainer_email).first()
            if trainer:
                print(f"  {trainer.name}: {len(student_names)} students")
        
        print(f"\n✅ Total students enrolled: {total_enrolled}")
        print("="*60)
        print("\n✅ Now restart your app: python app.py")
        print("="*60)

if __name__ == '__main__':
    assign_correct_students()