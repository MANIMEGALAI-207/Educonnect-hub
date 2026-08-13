from app import app, db, User, Enrollment, Attendance

with app.app_context():
    print("\n📊 STUDENT ATTENDANCE VIEW")
    print("="*60)
    
    # Get a student
    student = User.query.filter_by(name='Nithya', role='student').first()
    if not student:
        student = User.query.filter_by(role='student').first()
    
    if not student:
        print("❌ No student found!")
        exit()
    
    print(f"\n👤 Student: {student.name}")
    print("-" * 40)
    
    # Get all enrollments
    enrollments = Enrollment.query.filter_by(student_id=student.id).all()
    
    for enrollment in enrollments:
        course = enrollment.course
        batch = enrollment.batch
        
        if batch:
            records = Attendance.query.filter_by(
                student_id=student.id,
                batch_id=batch.id
            ).all()
            
            total = len(records)
            present = len([r for r in records if r.status == 'present'])
            absent = len([r for r in records if r.status == 'absent'])
            late = len([r for r in records if r.status == 'late'])
            percentage = round((present / total) * 100, 2) if total > 0 else 0
            
            print(f"\n📚 {course.title}")
            print(f"  Total Classes: {total}")
            print(f"  ✅ Present: {present} ({percentage}%)")
            print(f"  ❌ Absent: {absent}")
            print(f"  ⏳ Late: {late}")
        else:
            print(f"\n📚 {course.title}: No batch found")
exit()