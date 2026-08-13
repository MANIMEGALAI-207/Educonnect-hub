# step5_fixed.py
from app import app, db, User, Course, Assignment, AssignmentSubmission, Quiz, QuizAttempt, Enrollment

with app.app_context():
    student = User.query.filter_by(name='Dharun', role='student').first()
    if not student:
        print("❌ Student not found!")
        exit()
    
    print(f"\n👤 Student: {student.name}")
    
    # Check Communication Skills
    course = Course.query.filter_by(title='Communication skills').first()
    if not course:
        print("❌ Communication Skills course not found!")
        exit()
    
    assignments = Assignment.query.filter_by(course_id=course.id).all()
    print(f"\n📚 {course.title}: {len(assignments)} assignments")
    
    # Check submissions
    for a in assignments:
        sub = AssignmentSubmission.query.filter_by(
            assignment_id=a.id,
            student_id=student.id
        ).first()
        if sub:
            print(f"  ✅ {a.title}: {sub.marks_obtained} marks")
        else:
            print(f"  ❌ {a.title}: Not submitted")
    
    # Check quiz
    quiz = Quiz.query.filter_by(course_id=course.id).first()
    if quiz:
        attempt = QuizAttempt.query.filter_by(
            quiz_id=quiz.id,
            student_id=student.id
        ).first()
        if attempt:
            print(f"  ✅ Quiz: {attempt.score}%")
        else:
            print(f"  ❌ Quiz: Not attempted")
    else:
        print(f"  ❌ No quiz found for this course")
    
    # Check enrollment
    enrollment = Enrollment.query.filter_by(
        student_id=student.id,
        course_id=course.id
    ).first()
    if enrollment:
        print(f"\n📊 Progress: {enrollment.progress}%")
        if enrollment.progress >= 70:
            print(f"✅ Certificate: Eligible")
        else:
            print(f"❌ Certificate: Not Eligible (Need 70%)")
    else:
        print(f"\n❌ No enrollment found!")