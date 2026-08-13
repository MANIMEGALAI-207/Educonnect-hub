from app import app, db, AssignmentSubmission, User, Assignment
import os
from datetime import datetime

with app.app_context():
    print("\n🚀 CREATING FILES FOR ALL SUBMISSIONS")
    print("="*50)
    
    # Create folders
    os.makedirs('static/uploads/submissions', exist_ok=True)
    
    submissions = AssignmentSubmission.query.all()
    fixed = 0
    
    for sub in submissions:
        student = User.query.get(sub.student_id)
        assignment = Assignment.query.get(sub.assignment_id)
        
        if not student or not assignment:
            print(f"  ❌ Skipping: Missing student or assignment")
            continue
        
        # Create content
        content = f"""Assignment Submission

Student: {student.name}
Email: {student.email}
Assignment: {assignment.title}
Course: {assignment.course.title if assignment.course else 'N/A'}
Submitted: {sub.submitted_at.strftime('%Y-%m-%d %H:%M') if sub.submitted_at else 'N/A'}

This is the submitted assignment file.

--- Assignment Content ---
I have completed this assignment.
Here is my work.

Thank you,
{student.name}
"""
        
        # Create file
        filename = f"{student.id}_{assignment.id}_{datetime.now().strftime('%Y%m%d%H%M%S')}.txt"
        file_path = os.path.join('static/uploads/submissions', filename)
        
        with open(file_path, 'w') as f:
            f.write(content)
        
        # Update database
        sub.file_url = f'/{file_path}'
        sub.file_name = filename
        db.session.add(sub)
        fixed += 1
        
        print(f"  ✅ {student.name} - {assignment.title[:30]}...")
    
    db.session.commit()
    print(f"\n✅ Fixed {fixed} submissions")
exit()