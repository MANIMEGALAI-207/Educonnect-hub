# grade_empty_students.py
from app import app, db, AssignmentSubmission
import random

with app.app_context():
    print("\n🚀 GRADING EMPTY STUDENTS SUBMISSIONS")
    print("="*60)
    
    # Get submissions for Vaisak and Dharun
    from app import User
    students = ['Vaisak', 'Dharun']
    
    graded = 0
    for student_name in students:
        student = User.query.filter_by(name=student_name, role='student').first()
        if not student:
            print(f"❌ Student not found: {student_name}")
            continue
        
        submissions = AssignmentSubmission.query.filter_by(
            student_id=student.id,
            status='submitted'
        ).all()
        
        for submission in submissions:
            marks = random.randint(65, 95)
            submission.marks_obtained = marks
            submission.status = 'graded'
            submission.feedback = f"Good work! You scored {marks}%."
            db.session.add(submission)
            graded += 1
            print(f"  ✅ {student_name}: Graded {submission.file_name} - {marks} marks")
    
    db.session.commit()
    print(f"\n✅ Graded {graded} submissions!")