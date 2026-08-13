# grade_remaining_2.py
from app import app, db, AssignmentSubmission
import random

with app.app_context():
    print("\n🚀 GRADING REMAINING SUBMISSIONS")
    print("="*60)
    
    # Get all submitted submissions (not graded)
    submissions = AssignmentSubmission.query.filter_by(status='submitted').all()
    
    if not submissions:
        print("❌ No submissions to grade!")
        exit()
    
    graded = 0
    for submission in submissions:
        marks = random.randint(65, 95)
        submission.marks_obtained = marks
        submission.status = 'graded'
        submission.feedback = f"Good work! You scored {marks}%."
        db.session.add(submission)
        graded += 1
        print(f"  ✅ Graded: ID {submission.id} - {marks} marks")
    
    db.session.commit()
    print(f"\n✅ Graded {graded} submissions!")