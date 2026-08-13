# update_all_progress.py
from app import app, db, User, Enrollment, Assignment, AssignmentSubmission

with app.app_context():
    print("\n🚀 UPDATING PROGRESS FOR ALL STUDENTS")
    print("="*60)
    
    # Get all students
    students = User.query.filter_by(role='student').all()
    
    updated = 0
    for student in students:
        enrollments = Enrollment.query.filter_by(student_id=student.id).all()
        
        for enrollment in enrollments:
            assignments = Assignment.query.filter_by(course_id=enrollment.course_id).all()
            
            if assignments:
                total_assignments = len(assignments)
                completed_assignments = 0
                
                for assignment in assignments:
                    submission = AssignmentSubmission.query.filter_by(
                        assignment_id=assignment.id,
                        student_id=student.id
                    ).first()
                    if submission and submission.status == 'graded':
                        completed_assignments += 1
                
                progress = round((completed_assignments / total_assignments) * 100)
            else:
                progress = 0
            
            enrollment.progress = progress
            db.session.add(enrollment)
            updated += 1
            print(f"  ✅ {student.name} - {enrollment.course.title}: {progress}%")
    
    db.session.commit()
    print(f"\n✅ Updated {updated} enrollments!")