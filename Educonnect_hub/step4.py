# step4_fixed.py
from app import app, db, User, Course, Assignment, AssignmentSubmission, Quiz, QuizAttempt, Enrollment
from datetime import datetime, timedelta
import random

with app.app_context():
    # Find student
    student = User.query.filter_by(name='Dharun', role='student').first()
    if not student:
        print("❌ Student not found!")
        exit()
    
    print(f"👤 Student: {student.name}")
    
    # Find Communication Skills course
    course = Course.query.filter_by(title='Communication skills').first()
    if not course:
        print("❌ Course not found!")
        exit()
    
    print(f"📚 Course: {course.title}")
    
    # Get enrollment
    enrollment = Enrollment.query.filter_by(
        student_id=student.id,
        course_id=course.id
    ).first()
    
    if not enrollment:
        print("❌ Enrollment not found! Creating...")
        # Find a batch for this course
        batch = Batch.query.filter_by(course_id=course.id).first()
        if not batch:
            print("❌ No batch found!")
            exit()
        enrollment = Enrollment(
            student_id=student.id,
            course_id=course.id,
            batch_id=batch.id,
            payment_status='completed',
            status='active'
        )
        db.session.add(enrollment)
        db.session.commit()
        print("✅ Enrollment created!")
    
    # Get all assignments
    assignments = Assignment.query.filter_by(course_id=course.id).all()
    print(f"\n📝 Total assignments: {len(assignments)}")
    
    # Delete existing submissions for this student in this course (to reset)
    for a in assignments:
        AssignmentSubmission.query.filter_by(
            assignment_id=a.id,
            student_id=student.id
        ).delete()
    print("🗑️ Deleted existing submissions")
    
    # Submit first 3 assignments (50%)
    submitted_count = 0
    for i, assignment in enumerate(assignments[:3]):
        marks = random.randint(65, 90)
        submission = AssignmentSubmission(
            assignment_id=assignment.id,
            student_id=student.id,
            file_url='/static/uploads/sample.pdf',
            file_name=f'{assignment.title}.pdf',
            submitted_at=datetime.now() - timedelta(days=random.randint(1, 5)),
            status='graded',
            marks_obtained=marks
        )
        db.session.add(submission)
        print(f"  ✅ Submitted: {assignment.title} - {marks} marks")
        submitted_count += 1
    
    # Get quiz
    quiz = Quiz.query.filter_by(course_id=course.id).first()
    if quiz:
        # Delete existing quiz attempt
        QuizAttempt.query.filter_by(
            quiz_id=quiz.id,
            student_id=student.id
        ).delete()
        
        attempt = QuizAttempt(
            quiz_id=quiz.id,
            student_id=student.id,
            score=random.randint(60, 80),
            total_questions=len(quiz.questions),
            correct_answers=random.randint(3, 5),
            attempted_at=datetime.now() - timedelta(days=random.randint(1, 3))
        )
        db.session.add(attempt)
        print(f"  ✅ Quiz completed: {quiz.title}")
    
    # Calculate obtained marks
    obtained_marks = 0
    for assignment in assignments[:3]:
        sub = AssignmentSubmission.query.filter_by(
            assignment_id=assignment.id,
            student_id=student.id
        ).first()
        if sub:
            obtained_marks += sub.marks_obtained
    
    if quiz:
        attempt = QuizAttempt.query.filter_by(
            quiz_id=quiz.id,
            student_id=student.id
        ).first()
        if attempt:
            obtained_marks += attempt.score
    
    # Set progress to 50%
    enrollment.progress = 50
    db.session.add(enrollment)
    db.session.commit()
    
    print(f"\n📊 Obtained Marks: {obtained_marks}/600")
    print(f"📊 Progress: 50%")
    
    print("\n✅ Setup completed successfully!")