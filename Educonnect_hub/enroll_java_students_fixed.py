# enroll_java_students_fixed.py
from app import app, db, User, Course, Enrollment, Batch

with app.app_context():
    print("\n🚀 ENROLLING JAVA STUDENTS")
    print("="*60)
    
    # Find Java course
    course = Course.query.filter_by(title='Java').first()
    if not course:
        print("❌ Java course not found!")
        exit()
    
    print(f"✅ Found course: {course.title} (ID: {course.id})")
    
    # Find batch for Java
    batch = Batch.query.filter_by(course_id=course.id).first()
    if not batch:
        print("❌ No batch found for Java!")
        exit()
    
    print(f"✅ Found batch: {batch.batch_name} (ID: {batch.id})")
    
    # Java students (Abirami's students)
    java_students = ['Deepakshri', 'Varshini', 'Dharun', 'Dharshini']
    
    enrolled = 0
    for student_name in java_students:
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
        print(f"  ✅ {student_name} -> Java")
        enrolled += 1
    
    db.session.commit()
    print(f"\n✅ Total Java students enrolled: {enrolled}")