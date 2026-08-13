# fix_java_complete.py
from app import app, db, User, Course, Enrollment, Batch

with app.app_context():
    print("\n🚀 FIXING JAVA - COMPLETE")
    print("="*60)
    
    # Step 1: Find or create Java course
    course = Course.query.filter_by(title='Java').first()
    if not course:
        print("📚 Creating Java course...")
        trainer = User.query.filter_by(name='Abirami', role='trainer').first()
        if not trainer:
            print("❌ Trainer Abirami not found!")
            exit()
        
        course = Course(
            title='Java',
            description='Complete Java Programming Course',
            price=10000,
            category='Programming',
            trainer_id=trainer.id,
            is_published=True
        )
        db.session.add(course)
        db.session.commit()
        print(f"✅ Java course created! (ID: {course.id})")
    else:
        print(f"✅ Found Java course (ID: {course.id})")
    
    # Step 2: Find or create batch for Java
    batch = Batch.query.filter_by(course_id=course.id).first()
    if not batch:
        print("📚 Creating batch for Java...")
        batch = Batch(
            course_id=course.id,
            batch_name='Batch D - Evening',
            schedule_time='Mon to Fri 3.00 PM to 5.00 PM',
            max_students=30,
            current_students=0,
            status='upcoming'
        )
        db.session.add(batch)
        db.session.commit()
        print(f"✅ Batch created! (ID: {batch.id})")
    else:
        print(f"✅ Found batch: {batch.batch_name}")
    
    # Step 3: Enroll Java students
    java_students = ['Deepakshri', 'Varshini', 'Dharun', 'Dharshini']
    
    enrolled = 0
    for student_name in java_students:
        student = User.query.filter_by(name=student_name, role='student').first()
        if not student:
            print(f"  ❌ Student not found: {student_name}")
            continue
        
        existing = Enrollment.query.filter_by(
            student_id=student.id,
            course_id=course.id
        ).first()
        
        if existing:
            print(f"  ℹ️ Already enrolled: {student_name}")
            continue
        
        enrollment = Enrollment(
            student_id=student.id,
            course_id=course.id,
            batch_id=batch.id,
            payment_status='completed',
            status='active'
        )
        db.session.add(enrollment)
        print(f"  ✅ {student_name} -> Java")
        enrolled += 1
    
    db.session.commit()
    print(f"\n✅ Total Java students enrolled: {enrolled}")