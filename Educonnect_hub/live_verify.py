from app import app, db, LiveSession, Batch, Course

with app.app_context():
    sessions = LiveSession.query.all()
    print("\n📊 Updated Live Sessions:")
    for s in sessions:
        batch = Batch.query.get(s.batch_id)
        course = Course.query.get(batch.course_id) if batch else None
        status = "🔴 LIVE" if s.status == 'live' else "⏳ Scheduled"
        print(f"  {s.topic} - {course.title if course else 'Unknown'} - {status}")
exit()