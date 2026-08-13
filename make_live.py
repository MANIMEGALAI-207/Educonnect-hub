from app import app, db, LiveSession, Batch
from datetime import datetime

with app.app_context():
    # Check existing sessions
    sessions = LiveSession.query.all()
    
    if sessions:
        # Update first session to live
        session = sessions[0]
        session.status = 'live'
        session.meeting_link = "https://meet.jit.si/edunconnect_live"
        db.session.commit()
        print(f"✅ Session '{session.topic}' is now LIVE!")
        print(f"🔗 Link: {session.meeting_link}")
    else:
        # Create new live session
        batch = Batch.query.first()
        if batch:
            session = LiveSession(
                batch_id=batch.id,
                topic="Python Programming - LIVE CLASS",
                status='live',
                meeting_link="https://meet.jit.si/edunconnect_live",
                start_time=datetime.now()
            )
            db.session.add(session)
            db.session.commit()
            print(f"✅ New live session created!")
            print(f"📚 Topic: {session.topic}")
            print(f"🔗 Link: {session.meeting_link}")
        else:
            print("❌ No batch found. Please create a batch first.")