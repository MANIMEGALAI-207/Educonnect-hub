from app import app, db
from app import User

def create_admin():
    with app.app_context():
        print("="*50)
        print("👤 CREATING ADMIN USER")
        print("="*50)
        
        # Check if admin already exists
        admin = User.query.filter_by(email='admin@educonnect.com').first()
        if admin:
            print(f"✅ Admin already exists: {admin.name}")
            print(f"   Email: {admin.email}")
            print(f"   Password: admin123")
        else:
            # Create admin
            admin = User(
                name='System Admin',
                email='admin@educonnect.com',
                role='admin',
                is_approved=True,
                is_active=True
            )
            admin.set_password('admin123')
            db.session.add(admin)
            db.session.commit()
            print("✅ Admin created successfully!")
            print("   Email: admin@educonnect.com")
            print("   Password: admin123")
        
        print("="*50)
        print("📌 Now run: python app.py")
        print("="*50)

if __name__ == '__main__':
    create_admin()