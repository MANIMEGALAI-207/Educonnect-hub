from app import app, db, User, Enrollment

with app.app_context():
    student = User.query.filter_by(name='Dharun', role='student').first()
    if student:
        enrollments = Enrollment.query.filter_by(student_id=student.id).all()
        print(f"\n👤 {student.name}")
        for e in enrollments:
            print(f"  📚 {e.course.title}: {e.progress}%")
exit()