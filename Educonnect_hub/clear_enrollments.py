# clear_enrollments.py
from app import app, db, Enrollment

with app.app_context():
    print("\n🗑️ Clearing all enrollments...")
    Enrollment.query.delete()
    db.session.commit()
    print("✅ All enrollments cleared!")