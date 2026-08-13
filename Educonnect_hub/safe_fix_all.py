# safe_fix_all_updated.py
from app import app, db
from sqlalchemy import text
from sqlalchemy import inspect

with app.app_context():
    print("\n🚀 SAFE FIX - NO DATA LOSS")
    print("="*60)
    
    # Get existing columns
    inspector = inspect(db.engine)
    existing = [col['name'] for col in inspector.get_columns('assignments')]
    
    print(f"\n📋 Existing columns: {existing}")
    
    # All required columns
    columns = {
        'updated_at': 'DATETIME',
        'session_id': 'INTEGER',
        'instructions': 'TEXT',
        'passing_marks': 'INTEGER DEFAULT 40',
        'file_url': 'VARCHAR(500)',
        'file_name': 'VARCHAR(200)',
        'status': "VARCHAR(20) DEFAULT 'active'"  # ✅ ADD THIS
    }
    
    added = 0
    for col_name, col_type in columns.items():
        if col_name not in existing:
            try:
                db.session.execute(text(f"ALTER TABLE assignments ADD COLUMN {col_name} {col_type}"))
                db.session.commit()
                print(f"✅ Added: {col_name}")
                added += 1
            except Exception as e:
                print(f"⚠️ Error adding {col_name}: {e}")
                db.session.rollback()
        else:
            print(f"ℹ️ Already exists: {col_name}")
    
    if added == 0:
        print("\n✅ All columns exist! No changes made.")
    else:
        print(f"\n✅ Added {added} new columns! Your data is safe.")
    
    # Show summary
    from app import Assignment
    count = Assignment.query.count()
    print(f"\n📝 Total assignments in database: {count}")
    print("✅ All data preserved!")