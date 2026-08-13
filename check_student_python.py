# check_student_python_fixed.py
from app import app, db, User, Course, Assignment, Enrollment, AssignmentSubmission

with app.app_context():
    print("\n📊 STUDENT PYTHON ASSIGNMENTS")
    print("="*60)
    
    # Get a Python student
    student = User.query.filter_by(name='Nithya', role='student').first()
    if not student:
        print("❌ Student not found!")
        exit()
    
    print(f"\n👤 Student: {student.name}")
    
    # Find Python course
    course = Course.query.filter_by(title='Python').first()
    if not course:
        print("❌ Python course not found!")
        exit()
    
    assignments = Assignment.query.filter_by(course_id=course.id).all()
    print(f"\n📚 Python: {len(assignments)} assignments")
    
    if assignments:
        for a in assignments:
            # Check if submitted
            submitted = AssignmentSubmission.query.filter_by(
                assignment_id=a.id,
                student_id=student.id
            ).first()
            
            status = "✅ Submitted" if submitted else "⏳ Not Submitted"
            print(f"    📝 {a.title} - {status}")
    else:
        print("    ❌ No assignments found!")