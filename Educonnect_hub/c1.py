from app import app, db, User, AssignmentSubmission
import os

with app.app_context():
    # Get a submission
    submission = AssignmentSubmission.query.first()
    if submission:
        print(f"\n📄 Submission:")
        print(f"  File URL: {submission.file_url}")
        print(f"  File Name: {submission.file_name}")
        
        # Check if file exists
        file_path = submission.file_url.lstrip('/')
        full_path = os.path.join(os.getcwd(), file_path)
        print(f"  Full Path: {full_path}")
        print(f"  File Exists: {os.path.exists(full_path)}")
        
        if not os.path.exists(full_path):
            print("\n⚠️ File does not exist! Creating sample file...")
            # Create directory
            os.makedirs(os.path.dirname(full_path), exist_ok=True)
            # Create sample file
            with open(full_path, 'w') as f:
                f.write("Sample assignment content for testing.")
            print(f"✅ Sample file created: {full_path}")
exit()