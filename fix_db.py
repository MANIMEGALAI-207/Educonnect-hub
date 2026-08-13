from app import app, db
from sqlalchemy import text
from app import User

def fix_db():
    with app.app_context():
        print("="*50)
        print("🔧 FIXING DATABASE")
        print("="*50)
        
        # Add missing columns
        columns = [
            ('users', 'phone', 'VARCHAR(15) DEFAULT ""'),
            ('courses', 'original_price', 'FLOAT DEFAULT NULL'),
            ('courses', 'discount_percent', 'FLOAT DEFAULT 0'),
            ('courses', 'commission_percent', 'FLOAT DEFAULT 10')
        ]
        
        for table, column, datatype in columns:
            try:
                db.session.execute(text(f'SELECT {column} FROM {table} LIMIT 1'))
                print(f"✅ {column} already exists in {table}")
            except:
                db.session.execute(text(f'ALTER TABLE {table} ADD COLUMN {column} {datatype}'))
                db.session.commit()
                print(f"✅ {column} added to {table}")
        
        # Create admin
        admin = User.query.filter_by(email='admin@educonnect.com').first()
        if admin:
            print("✅ Admin already exists")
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
        print("🎉 DATABASE FIXED!")
        print("📌 Now run: python app.py")
        print("="*50)

if __name__ == '__main__':
    fix_db()