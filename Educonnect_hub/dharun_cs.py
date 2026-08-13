from app import app, db, User, Course, Enrollment, Assignment, AssignmentSubmission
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
    
    # Find enrollment
    enrollment = Enrollment.query.filter_by(
        student_id=student.id,
        course_id=course.id
    ).first()
    
    if not enrollment:
        print("❌ Enrollment not found!")
        exit()
    
    # Get assignments for this course
    assignments = Assignment.query.filter_by(course_id=course.id).all()
    print(f"📝 Assignments: {len(assignments)}")
    
    if assignments:
        # Submit first half of assignments (50% progress)
        total_assignments = len(assignments)
        submit_count = max(1, total_assignments // 2)  # 50%
        
        submitted = 0
        for i, assignment in enumerate(assignments[:submit_count]):
            # Check if already submitted
            existing = AssignmentSubmission.query.filter_by(
                assignment_id=assignment.id,
                student_id=student.id
            ).first()
            
            if not existing:
                submission = AssignmentSubmission(
                    assignment_id=assignment.id,
                    student_id=student.id,
                    file_url='/static/uploads/sample.pdf',
                    file_name='sample.pdf',
                    submitted_at=datetime.now() - timedelta(days=random.randint(1, 3)),
                    status='graded',
                    marks_obtained=random.randint(60, 90)
                )
                db.session.add(submission)
                print(f"  ✅ Submitted: {assignment.title}")
                submitted += 1
            else:
                print(f"  ℹ️ Already submitted: {assignment.title}")
                submitted += 1
        
        # Calculate progress
        progress = round((submitted / total_assignments) * 100)
        enrollment.progress = progress
        db.session.add(enrollment)
        print(f"\n📊 Progress updated to: {progress}%")
    else:
        # If no assignments, set progress to 50%
        enrollment.progress = 50
        db.session.add(enrollment)
        print("📊 No assignments found. Progress set to 50%")
    
    db.session.commit()
    print("\n✅ Progress updated successfully!")
exit()