# check_enrollments.py
from app import app, db, User, Course, Enrollment

with app.app_context():
    print("\n📊 CHECKING ENROLLMENTS")
    print("="*60)
    
    courses = Course.query.all()
    
    for course in courses:
        enrollments = Enrollment.query.filter_by(course_id=course.id).all()
        students = [User.query.get(e.student_id) for e in enrollments]
        print(f"\n📚 {course.title}")
        print(f"  Students enrolled: {len(students)}")
        for student in students:
            if student:
                print(f"    👤 {student.name}")