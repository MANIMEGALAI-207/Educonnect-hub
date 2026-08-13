from app import app, db
from sqlalchemy import text

def fix_columns():
    with app.app_context():
        print("="*50)
        print("🔧 ADDING MISSING COLUMNS")
        print("="*50)
        
        # Columns to add
        columns = [
            # Assignments table
            ('assignments', 'course_id', 'INTEGER REFERENCES courses(id)'),
            ('assignments', 'trainer_id', 'INTEGER REFERENCES users(id)'),
            # Quizzes table
            ('quizzes', 'course_id', 'INTEGER REFERENCES courses(id)'),
            ('quizzes', 'trainer_id', 'INTEGER REFERENCES users(id)'),
            # Study materials table
            ('study_materials', 'course_id', 'INTEGER REFERENCES courses(id)'),
            ('study_materials', 'trainer_id', 'INTEGER REFERENCES users(id)'),
        ]
        
        for table, column, datatype in columns:
            try:
                db.session.execute(text(f'ALTER TABLE {table} ADD COLUMN {column} {datatype}'))
                db.session.commit()
                print(f"✅ {column} added to {table}")
            except Exception as e:
                if "duplicate" in str(e).lower():
                    print(f"⏭️ {column} already exists in {table}")
                else:
                    print(f"⚠️ {e}")
        
        print("="*50)
        print("✅ ALL COLUMNS ADDED!")
        print("📌 Now restart: python app.py")

if __name__ == '__main__':
    fix_columns()