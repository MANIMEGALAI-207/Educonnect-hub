from app import app, db
from app import User

def reset_db():
    with app.app_context():
        print("="*50)
        print("🔄 RESETTING DATABASE")
        print("="*50)
        
        # Delete all tables and recreate
        db.drop_all()
        db.create_all()
        print("✅ Tables created successfully!")
        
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
        print("✅ Admin created: admin@educonnect.com / admin123")
        
        print("="*50)
        print("🎉 DATABASE RESET COMPLETE!")
        print("📌 Now run: python app.py")
        print("="*50)

if __name__ == '__main__':
    reset_db()