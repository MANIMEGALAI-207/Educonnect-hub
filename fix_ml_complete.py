# fix_ml_complete.py
from app import app, db, User, Course, Enrollment, Batch

with app.app_context():
    print("\n🚀 FIXING MACHINE LEARNING - COMPLETE")
    print("="*60)
    
    # Step 1: Find or create ML course
    course = Course.query.filter_by(title='Machine Learning').first()
    if not course:
        print("📚 Creating Machine Learning course...")
        trainer = User.query.filter_by(name='Thirunila', role='trainer').first()
        if not trainer:
            print("❌ Trainer Thirunila not found!")
            exit()
        
        course = Course(
            title='Machine Learning',
            description='Complete Machine Learning Course',
            price=25000,
            category='Data Science',
            trainer_id=trainer.id,
            is_published=True
        )
        db.session.add(course)
        db.session.commit()
        print(f"✅ Machine Learning course created! (ID: {course.id})")
    else:
        print(f"✅ Found Machine Learning course (ID: {course.id})")
    
    # Step 2: Find or create batch for ML
    batch = Batch.query.filter_by(course_id=course.id).first()
    if not batch:
        print("📚 Creating batch for Machine Learning...")
        batch = Batch(
            course_id=course.id,
            batch_name='Batch E - Evening',
            schedule_time='Mon to Fri 5.00 PM to 7.00 PM',
            max_students=30,
            current_students=0,
            status='upcoming'
        )
        db.session.add(batch)
        db.session.commit()
        print(f"✅ Batch created! (ID: {batch.id})")
    else:
        print(f"✅ Found batch: {batch.batch_name}")
    
    # Step 3: Enroll ML students
    ml_students = ['Kalai', 'Revathi', 'Ganesh', 'Surya']
    
    enrolled = 0
    for student_name in ml_students:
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
        print(f"  ✅ {student_name} -> Machine Learning")
        enrolled += 1
    
    db.session.commit()
    print(f"\n✅ Total Machine Learning students enrolled: {enrolled}")