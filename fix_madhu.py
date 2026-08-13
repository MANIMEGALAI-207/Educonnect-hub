from app import app, db, LiveSession, Batch, User, Course
from datetime import datetime

with app.app_context():
    # Get Madhumitha
    madhu = User.query.filter_by(email='madhu@trainer.com').first()
    
    if not madhu:
        print("❌ Madhumitha not found!")
        exit()
    
    # Get her course
    course = Course.query.filter_by(trainer_id=madhu.id).first()
    
    if not course:
        print("❌ No course found for Madhumitha!")
        exit()
    
    # Get her batch
    batch = Batch.query.filter_by(course_id=course.id).first()
    
    if not batch:
        print("❌ No batch found for Madhumitha's course!")
        exit()
    
    # Check if there's already a live session
    existing_live = LiveSession.query.filter_by(
        batch_id=batch.id,
        status='live'
    ).first()
    
    if existing_live:
        print(f"✅ Already have a live session: {existing_live.topic}")
        print(f"   Status: {existing_live.status}")
    else:
        # Create a live session
        session = LiveSession(
            batch_id=batch.id,
            topic="Python Programming - LIVE",
            status='live',
            meeting_link="https://hello.freeconference.com/conf/call/9378368",
            start_time=datetime.now()
        )
        db.session.add(session)
        db.session.commit()
        print(f"✅ Live session created for {madhu.name}'s course!")
        print(f"   Topic: {session.topic}")
        print(f"   Status: {session.status}")
        print(f"   Course: {course.title}")
    
    # Count live sessions for Madhu
    live_count = 0
    for c in Course.query.filter_by(trainer_id=madhu.id).all():
        for b in c.batches:
            for s in b.sessions:
                if s.status == 'live':
                    live_count += 1
    
    print(f"\n📊 Madhumitha's live sessions: {live_count}")
exit()