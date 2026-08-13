from app import app, db, User, Course, Enrollment, Batch

with app.app_context():
    # Find Communication Skills course
    course = Course.query.filter_by(title='Communication skills').first()
    if not course:
        print("❌ Course not found!")
        exit()
    
    print(f"\n📚 Course: {course.title}")
    print("-" * 40)
    
    # Find Dharun
    dharun = User.query.filter_by(name='Dharun', role='student').first()
    if not dharun:
        print("❌ Dharun not found!")
        exit()
    
    print(f"✅ Keeping student: {dharun.name} (ID: {dharun.id})")
    
    # Get all enrollments
    enrollments = Enrollment.query.filter_by(course_id=course.id).all()
    deleted = 0
    
    for e in enrollments:
        if e.student_id != dharun.id:
            # Delete enrollment
            print(f"  🗑️ Deleting: Student ID {e.student_id}")
            db.session.delete(e)
            deleted += 1
        else:
            print(f"  ✅ Keeping: {dharun.name}")
    
    db.session.commit()
    print(f"\n✅ Deleted {deleted} enrollments")
    
    # Update batch student count
    batch = Batch.query.filter_by(course_id=course.id).first()
    if batch:
        actual_count = Enrollment.query.filter_by(batch_id=batch.id).count()
        batch.current_students = actual_count
        db.session.add(batch)
        db.session.commit()
        print(f"✅ Batch updated: {batch.current_students} students")
exit()