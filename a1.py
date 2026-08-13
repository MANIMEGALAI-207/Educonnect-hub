from app import app, db
from sqlalchemy import text

with app.app_context():
    try:
        db.session.execute(text("ALTER TABLE attendance ADD COLUMN date DATE"))
        db.session.commit()
        print("✅ date column added successfully!")
    except Exception as e:
        if "duplicate column name" in str(e).lower():
            print("ℹ️ Column already exists")
        else:
            print(f"⚠️ Error: {e}")
            db.session.rollback()
exit()