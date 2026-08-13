from app import app, db
from sqlalchemy import text

def add_columns():
    with app.app_context():
        print("="*50)
        print("🔧 ADDING MISSING COLUMNS")
        print("="*50)
        
        # Check and add commission_percent
        try:
            db.session.execute(text('SELECT commission_percent FROM courses LIMIT 1'))
            print("✅ commission_percent already exists")
        except:
            db.session.execute(text('ALTER TABLE courses ADD COLUMN commission_percent FLOAT DEFAULT 10'))
            db.session.commit()
            print("✅ commission_percent added")
        
        # Check and add discount_percent
        try:
            db.session.execute(text('SELECT discount_percent FROM courses LIMIT 1'))
            print("✅ discount_percent already exists")
        except:
            db.session.execute(text('ALTER TABLE courses ADD COLUMN discount_percent FLOAT DEFAULT 0'))
            db.session.commit()
            print("✅ discount_percent added")
        
        # Check and add original_price
        try:
            db.session.execute(text('SELECT original_price FROM courses LIMIT 1'))
            print("✅ original_price already exists")
        except:
            db.session.execute(text('ALTER TABLE courses ADD COLUMN original_price FLOAT DEFAULT NULL'))
            db.session.commit()
            print("✅ original_price added")
        
        # Check and add phone to users
        try:
            db.session.execute(text('SELECT phone FROM users LIMIT 1'))
            print("✅ phone already exists")
        except:
            db.session.execute(text('ALTER TABLE users ADD COLUMN phone VARCHAR(15) DEFAULT ""'))
            db.session.commit()
            print("✅ phone added")
        
        print("\n" + "="*50)
        print("🎉 ALL COLUMNS ADDED SUCCESSFULLY!")
        print("="*50)
        print("\n✅ Your data is SAFE! Nothing was deleted.")
        print("📌 Now restart your app: python app.py")

if __name__ == '__main__':
    add_columns()