from app import app, db
from sqlalchemy import text

with app.app_context():
    try:
        # Add certificate_generated column
        db.session.execute(text("ALTER TABLE enrollments ADD COLUMN certificate_generated BOOLEAN DEFAULT 0"))
        db.session.commit()
        print("✅ certificate_generated column added successfully!")
    except Exception as e:
        if "duplicate column name" in str(e).lower():
            print("ℹ️ Column already exists")
        else:
            print(f"⚠️ Error: {e}")
            db.session.rollback()
    exit()