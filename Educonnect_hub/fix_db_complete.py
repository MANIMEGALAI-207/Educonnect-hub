from app import app, db
from app import User
from sqlalchemy import text

def fix_complete():
    with app.app_context():
        print("="*50)
        print("🔧 COMPLETE DATABASE FIX")
        print("="*50)
        
        # Step 1: Drop all tables
        print("\n📌 Dropping all tables...")
        db.drop_all()
        print("✅ All tables dropped!")
        
        # Step 2: Create all tables
        print("\n📌 Creating all tables...")
        db.create_all()
        print("✅ All tables created!")
        
        # Step 3: Check tables
        print("\n📋 Tables created:")
        result = db.session.execute(text("SELECT name FROM sqlite_master WHERE type='table'"))
        for t in result.fetchall():
            print(f"  - {t[0]}")
        
        # Step 4: Create admin
        print("\n📌 Creating admin user...")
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
        
        print("\n" + "="*50)
        print("🎉 DATABASE FIXED SUCCESSFULLY!")
        print("📌 Now run: python app.py")
        print("="*50)

if __name__ == '__main__':
    fix_complete()