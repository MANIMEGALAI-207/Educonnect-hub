# verify_batches_final.py
from app import app, db, Batch, Enrollment, Course

with app.app_context():
    print("\n📊 FINAL BATCH VERIFICATION")
    print("="*60)
    
    batches = Batch.query.order_by(Batch.id).all()
    
    for batch in batches:
        course = Course.query.get(batch.course_id)
        course_name = course.title if course else "No Course"
        count = Enrollment.query.filter_by(batch_id=batch.id).count()
        print(f"  {batch.batch_name} | {course_name} | {count} students")
    
    print(f"\n✅ Total batches: {len(batches)}")