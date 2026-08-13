# create_ml_batch.py
from app import app, db, Batch, Course

with app.app_context():
    print("\n🚀 CREATING BATCH FOR MACHINE LEARNING")
    print("="*60)
    
    # Find ML course
    course = Course.query.filter_by(title='Machine Learning').first()
    if not course:
        print("❌ Machine Learning course not found!")
        exit()
    
    print(f"✅ Found course: {course.title} (ID: {course.id})")
    
    # Check if batch already exists
    existing = Batch.query.filter_by(course_id=course.id).first()
    if existing:
        print(f"ℹ️ Batch already exists! (ID: {existing.id})")
        print(f"  Batch Name: {existing.batch_name}")
        exit()
    
    # Create batch
    batch = Batch(
        course_id=course.id,
        batch_name='Batch E - Evening',
        schedule_time='Mon to Fri 5.00 PM to 7.00 PM',
        max_students=30,
        current_students=0,
        status='upcoming'
    )
    db.session.add(batch)
    db.session.commit()
    
    print(f"\n✅ Batch created successfully!")
    print(f"  Batch: {batch.batch_name}")
    print(f"  Course: {course.title}")