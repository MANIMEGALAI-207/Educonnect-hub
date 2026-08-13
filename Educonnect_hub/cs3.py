from app import app, db, User, Course, Enrollment

with app.app_context():
    # Find Communication Skills course
    course = Course.query.filter_by(title='Communication skills').first()
    if not course:
        print("❌ Course not found!")
        exit()
    
    print(f"\n📚 Course: {course.title}")
    print("-" * 40)
    
    enrollments = Enrollment.query.filter_by(course_id=course.id).all()
    print(f"📝 Total enrollments: {len(enrollments)}")
    
    for e in enrollments:
        student = User.query.get(e.student_id)
        if student:
            print(f"  👤 {student.name}")
        else:
            print(f"  ❌ Unknown")
    
    # Check batch count
    from app import Batch
    batch = Batch.query.filter_by(course_id=course.id).first()
    if batch:
        print(f"\n📊 Batch: {batch.batch_name}")
        print(f"  Students: {batch.current_students}")
exit()