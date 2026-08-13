from app import app, db, User, Course, Enrollment

with app.app_context():
    # Find Communication Skills course
    course = Course.query.filter_by(title='Communication skills').first()
    if not course:
        print("❌ Course not found!")
        exit()
    
    print(f"\n📚 Course: {course.title}")
    print("-" * 40)
    
    # Get all enrollments
    enrollments = Enrollment.query.filter_by(course_id=course.id).all()
    print(f"📝 Total enrollments: {len(enrollments)}")
    
    for e in enrollments:
        student = User.query.get(e.student_id)
        if student:
            print(f"  👤 {student.name} (ID: {student.id})")
        else:
            print(f"  ❌ Unknown (ID: {e.student_id})")
exit()