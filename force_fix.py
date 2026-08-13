from app import app, db
from sqlalchemy import text
from werkzeug.security import generate_password_hash
from datetime import datetime

def force_fix():
    with app.app_context():
        print("="*50)
        print("🚀 FORCE FIX")
        print("="*50)
        
        # Create admin using direct SQL
        try:
            result = db.session.execute(text("SELECT COUNT(*) FROM users WHERE email='admin@educonnect.com'"))
            count = result.fetchone()[0]
            
            if count > 0:
                print("✅ Admin already exists!")
            else:
                password_hash = generate_password_hash('admin123')
                db.session.execute(
                    text("""
                        INSERT INTO users (
                            name, email, password_hash, role, is_approved, is_active, 
                            created_at, updated_at, phone, profile_pic, wallet_balance
                        ) VALUES (
                            'System Admin', 'admin@educonnect.com', :pwd, 'admin', 1, 1,
                            :now, :now, '', 'default.jpg', 0.0
                        )
                    """),
                    {"pwd": password_hash, "now": datetime.now()}
                )
                db.session.commit()
                print("✅ Admin created: admin@educonnect.com / admin123")
        except Exception as e:
            print(f"⚠️ Error: {e}")
            print("Trying to create with simpler query...")
            try:
                password_hash = generate_password_hash('admin123')
                db.session.execute(
                    text("INSERT INTO users (name, email, password_hash, role) VALUES ('System Admin', 'admin@educonnect.com', :pwd, 'admin')"),
                    {"pwd": password_hash}
                )
                db.session.commit()
                print("✅ Admin created: admin@educonnect.com / admin123")
            except Exception as e2:
                print(f"❌ Error: {e2}")
        
        print("="*50)
        print("📌 Now run: python app.py")
        print("="*50)

if __name__ == '__main__':
    force_fix()