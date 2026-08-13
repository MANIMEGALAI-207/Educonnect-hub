# check_all_batches.py
from app import app, db, Batch, Course

with app.app_context():
    print("\n📊 ALL BATCHES")
    print("="*60)
    
    batches = Batch.query.order_by(Batch.id).all()
    for batch in batches:
        course = Course.query.get(batch.course_id)
        course_name = course.title if course else "No Course"
        print(f"ID: {batch.id} | {batch.batch_name} | Course: {course_name}")