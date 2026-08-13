# add_status_column.py
from app import app, db
from sqlalchemy import text

with app.app_context():
    try:
        db.session.execute(text("ALTER TABLE assignments ADD COLUMN status VARCHAR(20) DEFAULT 'active'"))
        db.session.commit()
        print("✅ status column added successfully!")
    except Exception as e:
        if "duplicate column name" in str(e).lower():
            print("ℹ️ status already exists")
        else:
            print(f"⚠️ Error: {e}")
            db.session.rollback()