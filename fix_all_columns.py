from app import app, db
from sqlalchemy import text
from app import User
from datetime import datetime

def fix_all():
    with app.app_context():
        print("="*50)
        print("🔧 ADDING ALL MISSING COLUMNS")
        print("="*50)
        
        # Users table columns
        user_columns = [
            ('phone', 'VARCHAR(15) DEFAULT ""'),
            ('profile_pic', 'VARCHAR(200) DEFAULT "default.jpg"'),
            ('wallet_balance', 'FLOAT DEFAULT 0.0'),
            ('expertise', 'VARCHAR(200) DEFAULT NULL'),
            ('qualification', 'VARCHAR(200) DEFAULT NULL'),
            ('kyc_document', 'VARCHAR(200) DEFAULT NULL')
        ]
        
        for col, dtype in user_columns:
            try:
                db.session.execute(text(f'ALTER TABLE users ADD COLUMN {col} {dtype}'))
                db.session.commit()
                print(f"✅ {col} added to users")
            except:
                print(f"⏭️ {col} already exists in users")
        
        # Courses table columns
        course_columns = [
            ('original_price', 'FLOAT DEFAULT NULL'),
            ('discount_percent', 'FLOAT DEFAULT 0'),
            ('commission_percent', 'FLOAT DEFAULT 10'),
            ('thumbnail', 'VARCHAR(200) DEFAULT "course_default.jpg"'),
            ('syllabus_url', 'VARCHAR(200) DEFAULT NULL')
        ]
        
        for col, dtype in course_columns:
            try:
                db.session.execute(text(f'ALTER TABLE courses ADD COLUMN {col} {dtype}'))
                db.session.commit()
                print(f"✅ {col} added to courses")
            except:
                print(f"⏭️ {col} already exists in courses")
        
        # Create admin
        admin = User.query.filter_by(email='admin@educonnect.com').first()
        if admin:
            print(f"✅ Admin already exists: {admin.email}")
        else:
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
        print("🎉 ALL FIXED!")
        print("📌 Now run: python app.py")
        print("="*50)

if __name__ == '__main__':
    fix_all()