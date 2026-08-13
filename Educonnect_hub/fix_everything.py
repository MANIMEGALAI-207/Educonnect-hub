from app import app, db, User, Course, Batch, Enrollment
from datetime import datetime, timedelta

def fix_everything():
    with app.app_context():
        print("="*60)
        print("🚀 FIXING EVERYTHING - ONE CLICK!")
        print("="*60)
        
        # 1. Get all trainers and students
        trainers = User.query.filter_by(role='trainer', is_approved=True).all()
        students = User.query.filter_by(role='student').all()
        
        print(f"\n👨‍🏫 Trainers: {len(trainers)}")
        print(f"👨‍🎓 Students: {len(students)}")
        
        # 2. For each trainer, create a course and batch if not exists
        for trainer in trainers:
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
                print(f"✅ Course created for {trainer.name}")
            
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
                print(f"✅ Batch created for {trainer.name}")
        
        # 3. Enroll all students with trainers (4 per trainer)
        student_index = 0
        total_enrolled = 0
        
        for trainer in trainers:
            course = Course.query.filter_by(trainer_id=trainer.id).first()
            batch = Batch.query.filter_by(course_id=course.id).first()
            
            if not course or not batch:
                continue
            
            for i in range(4):
                if student_index < len(students):
                    student = students[student_index]
                    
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
                    
                    student_index += 1
        
        db.session.commit()
        
        print("\n" + "="*60)
        print(f"✅ {total_enrolled} students enrolled successfully!")
        print("="*60)
        
        print("\n📊 SUMMARY:")
        print(f"  Trainers: {len(trainers)}")
        print(f"  Students: {len(students)}")
        print(f"  Enrollments: {Enrollment.query.count()}")
        print("="*60)
        print("\n✅ Now restart your app: python app.py")
        print("="*60)

if __name__ == '__main__':
    fix_everything()