from app import app, db
from sqlalchemy import text

with app.app_context():
    try:
        db.session.execute(text('ALTER TABLE users ADD COLUMN phone VARCHAR(15) DEFAULT ""'))
        db.session.commit()
        print("✅ Phone column added successfully!")
    except Exception as e:
        if "duplicate column" in str(e).lower():
            print("✅ Phone column already exists!")
        else:
            print(f"Error: {e}")
exit()