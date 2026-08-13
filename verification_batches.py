# verify_batches.py
from app import app, db, Batch, Course

with app.app_context():
    print("\n📊 FINAL BATCHES")
    print("="*60)
    
    batches = Batch.query.order_by(Batch.id).all()
    for batch in batches:
        course = Course.query.get(batch.course_id)
        course_name = course.title if course else "No Course"
        enrollments = len(batch.enrollments) if batch.enrollments else 0
        print(f"  {batch.batch_name} | Course: {course_name} | Students: {enrollments}")
    
    print(f"\n✅ Total batches: {len(batches)}")