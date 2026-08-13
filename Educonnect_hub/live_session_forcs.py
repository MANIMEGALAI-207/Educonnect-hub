from app import app, db, LiveSession, Batch, Course
from datetime import datetime, timedelta

with app.app_context():
    # Find Communication Skills course
    course = Course.query.filter_by(title='Communication skills').first()
    if not course:
        print("❌ Course not found!")
        exit()
    
    # Find batch for this course
    batch = Batch.query.filter_by(course_id=course.id).first()
    if not batch:
        print("❌ Batch not found!")
        exit()
    
    # Check if session already exists
    existing = LiveSession.query.filter_by(batch_id=batch.id).first()
    if existing:
        print(f"ℹ️ Session already exists: {existing.topic}")
        # Update to live
        existing.status = 'live'
        existing.start_time = datetime.now()
        db.session.add(existing)
        print("✅ Session updated to LIVE!")
    else:
        # Create new live session
        session = LiveSession(
            batch_id=batch.id,
            topic="Communication Skills - Live Class",
            start_time=datetime.now(),
            status='live',
            meeting_link='https://hello.freeconference.com/conf/call/9378368'
        )
        db.session.add(session)
        print("✅ Live session created!")
    
    db.session.commit()
exit()