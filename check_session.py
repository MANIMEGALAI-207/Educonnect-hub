from app import app, db, LiveSession

with app.app_context():
    sessions = LiveSession.query.all()
    print(f"Total Sessions: {len(sessions)}")
    for s in sessions:
        print(f"ID: {s.id}, Topic: {s.topic}, Status: {s.status}, Link: {s.meeting_link}")