from app import app, db
from sqlalchemy import inspect

with app.app_context():
    inspector = inspect(db.engine)
    columns = inspector.get_columns('attendance')
    print("\n📋 Attendance Table Structure:")
    for col in columns:
        print(f"  - {col['name']} ({col['type']})")
exit()