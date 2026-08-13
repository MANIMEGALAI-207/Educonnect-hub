# fix_comm_students.py
from app import app, db, User, Course, Enrollment, Batch

with app.app_context():
    print("\n🚀 FIXING COMMUNICATION SKILLS STUDENTS")
    print("="*50)
    
    # Find course
    course = Course.query.filter_by(title='Communication skills').first()
    if not course:
        print("❌ Course not found!")
        exit()
    
    print(f"📚 Course: {course.title}")
    
    # Find Dharun
    dharun = User.query.filter_by(name='Dharun', role='student').first()
    if not dharun:
        print("❌ Dharun not found!")
        exit()
    
    print(f"👤 Keeping student: {dharun.name} (ID: {dharun.id})")
    
    # Remove all other students
    enrollments = Enrollment.query.filter_by(course_id=course.id).all()
    deleted = 0
    
    for e in enrollments:
        if e.student_id != dharun.id:
            db.session.delete(e)
            deleted += 1
    
    db.session.commit()
    print(f"🗑️ Deleted {deleted} enrollments")
    
    # Update batch
    batch = Batch.query.filter_by(course_id=course.id).first()
    if batch:
        count = Enrollment.query.filter_by(batch_id=batch.id).count()
        batch.current_students = count
        db.session.add(batch)
        db.session.commit()
        print(f"✅ Batch updated: {count} students")
    
    # Final verification
    print("\n📊 FINAL VERIFICATION")
    print("-" * 30)
    final = Enrollment.query.filter_by(course_id=course.id).all()
    for e in final:
        student = User.query.get(e.student_id)
        if student:
            print(f"  👤 {student.name}")
    
    print(f"\n✅ Total: {len(final)} student(s)")
    print("="*50)