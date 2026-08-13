from app import app, db
from sqlalchemy import text

with app.app_context():
    # Add course_id to assignments table
    try:
        db.session.execute(text('ALTER TABLE assignments ADD COLUMN course_id INTEGER REFERENCES courses(id)'))
        db.session.commit()
        print("✅ course_id added to assignments table")
    except Exception as e:
        print(f"⚠️ Error: {e}")
    
    # Add trainer_id to assignments table
    try:
        db.session.execute(text('ALTER TABLE assignments ADD COLUMN trainer_id INTEGER REFERENCES users(id)'))
        db.session.commit()
        print("✅ trainer_id added to assignments table")
    except Exception as e:
        print(f"⚠️ Error: {e}")
    
    # Add course_id to quizzes table
    try:
        db.session.execute(text('ALTER TABLE quizzes ADD COLUMN course_id INTEGER REFERENCES courses(id)'))
        db.session.commit()
        print("✅ course_id added to quizzes table")
    except Exception as e:
        print(f"⚠️ Error: {e}")
    
    # Add trainer_id to quizzes table
    try:
        db.session.execute(text('ALTER TABLE quizzes ADD COLUMN trainer_id INTEGER REFERENCES users(id)'))
        db.session.commit()
        print("✅ trainer_id added to quizzes table")
    except Exception as e:
        print(f"⚠️ Error: {e}")
    
    # Add course_id to study_materials table
    try:
        db.session.execute(text('ALTER TABLE study_materials ADD COLUMN course_id INTEGER REFERENCES courses(id)'))
        db.session.commit()
        print("✅ course_id added to study_materials table")
    except Exception as e:
        print(f"⚠️ Error: {e}")
    
    # Add trainer_id to study_materials table
    try:
        db.session.execute(text('ALTER TABLE study_materials ADD COLUMN trainer_id INTEGER REFERENCES users(id)'))
        db.session.commit()
        print("✅ trainer_id added to study_materials table")
    except Exception as e:
        print(f"⚠️ Error: {e}")

exit()