# check_student_assignments.py
from app import app, db, User, Assignment, Enrollment

with app.app_context():
    print("\n📊 STUDENT ASSIGNMENTS VIEW")
    print("="*60)
    
    # Check for Java student
    java_students = ['Deepakshri', 'Varshini', 'Dharun', 'Dharshini']
    
    for student_name in java_students:
        student = User.query.filter_by(name=student_name, role='student').first()
        if not student:
            continue
        
        print(f"\n👤 {student_name}")
        enrollments = Enrollment.query.filter_by(student_id=student.id).all()
        
        for enrollment in enrollments:
            course = enrollment.course
            assignments = Assignment.query.filter_by(course_id=course.id).all()
            print(f"  📚 {course.title}: {len(assignments)} assignments")
            for assignment in assignments:
                print(f"    📝 {assignment.title}")