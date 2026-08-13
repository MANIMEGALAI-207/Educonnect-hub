# add_instructions_column.py
from app import app, db
from sqlalchemy import text

with app.app_context():
    try:
        # Add instructions column to assignments table
        db.session.execute(text("ALTER TABLE assignments ADD COLUMN instructions TEXT"))
        db.session.commit()
        print("✅ 'instructions' column added successfully!")
    except Exception as e:
        print(f"⚠️ Column might already exist: {e}")
        db.session.rollback()