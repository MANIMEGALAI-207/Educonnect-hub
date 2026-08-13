from app import app, db
from app import User
from werkzeug.security import generate_password_hash
from datetime import datetime
from sqlalchemy import text

def fix_admin():
    with app.app_context():
        print("="*50)
        print("🔧 FIXING ADMIN")
        print("="*50)
        
        # Check if users table exists
        try:
            result = db.session.execute(text("SELECT COUNT(*) FROM users"))
            count = result.fetchone()[0]
            print(f"✅ Users table exists with {count} users")
        except:
            print("❌ Users table doesn't exist! Creating all tables...")
            db.create_all()
            print("✅ Tables created!")
        
        # Check if admin exists
        admin = User.query.filter_by(email='admin@educonnect.com').first()
        
        if admin:
            print(f"✅ Admin already exists: {admin.email}")
            print(f"   Password: admin123")
        else:
            # Try to create admin
            try:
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
            except Exception as e:
                print(f"⚠️ Error creating admin: {e}")
                # Try SQL method
                try:
                    password_hash = generate_password_hash('admin123')
                    db.session.execute(
                        text("INSERT INTO users (name, email, password_hash, role, is_approved, is_active, created_at) "
                             "VALUES ('System Admin', 'admin@educonnect.com', :pwd, 'admin', 1, 1, :now)"),
                        {"pwd": password_hash, "now": datetime.now()}
                    )
                    db.session.commit()
                    print("✅ Admin created using SQL: admin@educonnect.com / admin123")
                except Exception as e2:
                    print(f"❌ Error: {e2}")
        
        print("="*50)
        print("📌 Now run: python app.py")
        print("="*50)

if __name__ == '__main__':
    fix_admin()