from app import app, db, User

def fix_email():
    with app.app_context():
        print("="*50)
        print("📧 FIXING STUDENT EMAIL")
        print("="*50)
        
        # Find the student with wrong email
        old_email = 'mahalakshmi@gmail.com'
        new_email = 'maha@gmail.com'
        
        student = User.query.filter_by(email=old_email).first()
        
        if student:
            print(f"✅ Found student: {student.name}")
            print(f"   Old Email: {student.email}")
            
            # Update email
            student.email = new_email
            db.session.commit()
            
            print(f"   New Email: {student.email}")
            print(f"✅ Email updated successfully!")
        else:
            print(f"❌ Student not found with email: {old_email}")
            print(f"   Creating new student...")
            
            # Create student if doesn't exist
            new_student = User(
                name='Mahalakshmi',
                email='maha@gmail.com',
                role='student',
                is_approved=True,
                is_active=True
            )
            new_student.set_password('password123')
            db.session.add(new_student)
            db.session.commit()
            
            print(f"✅ Created new student: {new_student.name}")
            print(f"   Email: {new_student.email}")
            print(f"   Password: password123")
        
        # Verify
        print("\n📊 VERIFICATION:")
        verify = User.query.filter_by(email='maha@gmail.com').first()
        if verify:
            print(f"  ✅ Student found: {verify.name} ({verify.email})")
        else:
            print("  ❌ Student not found after update!")
        
        print("="*50)

if __name__ == '__main__':
    fix_email()