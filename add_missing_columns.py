# add_missing_columns.py
from app import app, db
from sqlalchemy import text

with app.app_context():
    print("\n🚀 ADDING MISSING COLUMNS TO ASSIGNMENTS")
    print("="*60)
    
    columns_to_add = [
        ('instructions', 'TEXT'),
        ('passing_marks', 'INTEGER'),
        ('file_url', 'VARCHAR(500)'),
        ('file_name', 'VARCHAR(200)')
    ]
    
    for col_name, col_type in columns_to_add:
        try:
            db.session.execute(text(f"ALTER TABLE assignments ADD COLUMN {col_name} {col_type}"))
            db.session.commit()
            print(f"✅ Added column: {col_name}")
        except Exception as e:
            if "duplicate column name" in str(e).lower():
                print(f"ℹ️ Column already exists: {col_name}")
            else:
                print(f"⚠️ Error adding {col_name}: {e}")
            db.session.rollback()
    
    print("\n✅ Fix completed!")