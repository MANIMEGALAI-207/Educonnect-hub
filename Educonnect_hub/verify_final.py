# verify_final.py
from app import app, db, User, Course, Enrollment

with app.app_context():
    print("\n📊 FINAL VERIFICATION")
    print("="*60)
    
    # Get a student to check
    student = User.query.filter_by(role='student').first()
    if student:
        print(f"\n👤 Student: {student.name}")
        enrollments = Enrollment.query.filter_by(student_id=student.id).all()
        print(f"  Total courses enrolled: {len(enrollments)}")
        for enrollment in enrollments:
            print(f"    📚 {enrollment.course.title}")
    
    print("\n📚 Course wise students:")
    courses = Course.query.all()
    for course in courses:
        enrollments = Enrollment.query.filter_by(course_id=course.id).all()
        students = [User.query.get(e.student_id) for e in enrollments if User.query.get(e.student_id)]
        print(f"\n  {course.title}: {len(students)} students")
        for student in students:
            print(f"    👤 {student.name}")