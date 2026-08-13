# enroll_ml_students.py
from app import app, db, User, Course, Enrollment, Batch

with app.app_context():
    print("\n🚀 ENROLLING MACHINE LEARNING STUDENTS")
    print("="*60)
    
    # Find ML course
    course = Course.query.filter_by(title='Machine Learning').first()
    if not course:
        print("❌ Machine Learning course not found!")
        exit()
    
    print(f"✅ Found course: {course.title} (ID: {course.id})")
    
    # Find batch for ML
    batch = Batch.query.filter_by(course_id=course.id).first()
    if not batch:
        print("❌ No batch found for Machine Learning!")
        exit()
    
    print(f"✅ Found batch: {batch.batch_name} (ID: {batch.id})")
    
    # ML students (Thirunila's students)
    ml_students = ['Kalai', 'Revathi', 'Ganesh', 'Surya']
    
    enrolled = 0
    for student_name in ml_students:
        student = User.query.filter_by(name=student_name, role='student').first()
        if not student:
            print(f"  ❌ Student not found: {student_name}")
            continue
        
        # Check if already enrolled
        existing = Enrollment.query.filter_by(
            student_id=student.id,
            course_id=course.id
        ).first()
        
        if existing:
            print(f"  ℹ️ Already enrolled: {student_name}")
            continue
        
        # Enroll
        enrollment = Enrollment(
            student_id=student.id,
            course_id=course.id,
            batch_id=batch.id,
            payment_status='completed',
            status='active'
        )
        db.session.add(enrollment)
        
        # Update batch student count
        batch.current_students = (batch.current_students or 0) + 1
        
        print(f"  ✅ {student_name} -> Machine Learning")
        enrolled += 1
    
    db.session.commit()
    print(f"\n✅ Total Machine Learning students enrolled: {enrolled}")