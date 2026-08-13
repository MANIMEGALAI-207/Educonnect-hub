# update_progress_with_quizzes.py
from app import app, db, User, Enrollment, Assignment, AssignmentSubmission, Quiz, QuizAttempt

with app.app_context():
    print("\n🚀 UPDATING PROGRESS WITH QUIZZES")
    print("="*60)
    
    students = User.query.filter_by(role='student').all()
    
    updated = 0
    for student in students:
        enrollments = Enrollment.query.filter_by(student_id=student.id).all()
        
        for enrollment in enrollments:
            course = enrollment.course
            
            # Count total assignments
            assignments = Assignment.query.filter_by(course_id=course.id).all()
            total_assignments = len(assignments)
            
            # Count completed assignments
            completed_assignments = 0
            for assignment in assignments:
                submission = AssignmentSubmission.query.filter_by(
                    assignment_id=assignment.id,
                    student_id=student.id
                ).first()
                if submission and submission.status == 'graded':
                    completed_assignments += 1
            
            # Count total quizzes
            quizzes = Quiz.query.filter_by(course_id=course.id).all()
            total_quizzes = len(quizzes)
            
            # Count completed quizzes
            completed_quizzes = 0
            for quiz in quizzes:
                attempt = QuizAttempt.query.filter_by(
                    quiz_id=quiz.id,
                    student_id=student.id
                ).first()
                if attempt:
                    completed_quizzes += 1
            
            # Calculate progress (50% assignments + 50% quizzes)
            total_items = total_assignments + total_quizzes
            completed_items = completed_assignments + completed_quizzes
            
            if total_items > 0:
                progress = round((completed_items / total_items) * 100)
            else:
                progress = 0
            
            enrollment.progress = progress
            db.session.add(enrollment)
            updated += 1
            
            print(f"  ✅ {student.name} - {course.title}: {progress}%")
    
    db.session.commit()
    print(f"\n✅ Updated {updated} enrollments!")