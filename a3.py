from app import app, db
from sqlalchemy import text

with app.app_context():
    print("\n🚀 FIXING ATTENDANCE TABLE - ALL COLUMNS")
    print("="*50)
    
    # All required columns
    columns = {
        'batch_id': 'INTEGER',
        'session_id': 'INTEGER',
        'date': 'DATE',
        'status': "VARCHAR(20) DEFAULT 'present'",
        'marked_by': 'INTEGER',
        'created_at': 'DATETIME DEFAULT CURRENT_TIMESTAMP'
    }
    
    # Get existing columns
    from sqlalchemy import inspect
    inspector = inspect(db.engine)
    existing = [col['name'] for col in inspector.get_columns('attendance')]
    
    print(f"\n📋 Existing columns: {existing}")
    
    added = 0
    for col_name, col_type in columns.items():
        if col_name not in existing:
            try:
                db.session.execute(text(f"ALTER TABLE attendance ADD COLUMN {col_name} {col_type}"))
                db.session.commit()
                print(f"  ✅ Added: {col_name}")
                added += 1
            except Exception as e:
                print(f"  ⚠️ Error adding {col_name}: {e}")
                db.session.rollback()
        else:
            print(f"  ℹ️ Already exists: {col_name}")
    
    if added == 0:
        print("\n✅ All columns already exist!")
    else:
        print(f"\n✅ Added {added} new columns!")
    
    # Verify final columns
    inspector = inspect(db.engine)
    columns = [col['name'] for col in inspector.get_columns('attendance')]
    print(f"\n📋 Final columns: {columns}")
    print("="*50)
exit()