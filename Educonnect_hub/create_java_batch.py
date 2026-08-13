# create_java_batch.py
from app import app, db, Batch, Course

with app.app_context():
    print("\n🚀 CREATING BATCH FOR JAVA")
    print("="*60)
    
    # Find Java course
    course = Course.query.filter_by(title='Java').first()
    if not course:
        print("❌ Java course not found!")
        exit()
    
    # Check if batch already exists
    existing = Batch.query.filter_by(course_id=course.id, batch_name='Batch D - Evening').first()
    if existing:
        print(f"ℹ️ Batch already exists! (ID: {existing.id})")
        exit()
    
    # Create batch
    batch = Batch(
        course_id=course.id,
        batch_name='Batch D - Evening',
        schedule_time='Mon to Fri 3.00 PM to 5.00 PM',
        max_students=30,
        current_students=0,
        status='upcoming'
    )
    db.session.add(batch)
    db.session.commit()
    
    print(f"✅ Batch created successfully!")
    print(f"  Batch: {batch.batch_name}")
    print(f"  Course: {course.title}")