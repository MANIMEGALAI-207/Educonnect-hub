from app import app, db, AssignmentSubmission
import os

with app.app_context():
    print("\n🚀 CREATING MISSING FILES")
    print("="*50)
    
    submissions = AssignmentSubmission.query.all()
    created = 0
    
    for sub in submissions:
        if sub.file_url:
            file_path = sub.file_url.lstrip('/')
            full_path = os.path.join(os.getcwd(), file_path)
            
            # Create directory if not exists
            os.makedirs(os.path.dirname(full_path), exist_ok=True)
            
            # Create file if not exists
            if not os.path.exists(full_path):
                content = f"""Assignment Submission

Student ID: {sub.student_id}
Assignment ID: {sub.assignment_id}
Submitted: {sub.submitted_at}

This is a sample submission file.
"""
                with open(full_path, 'w') as f:
                    f.write(content)
                print(f"  ✅ Created: {sub.file_name}")
                created += 1
            else:
                print(f"  ℹ️ Already exists: {sub.file_name}")
    
    print(f"\n✅ Created {created} files")
exit()