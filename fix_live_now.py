from app import app, db, LiveSession
from datetime import datetime

def fix_live_now():
    with app.app_context():
        print("="*60)
        print("🔴 FIXING 'LIVE NOW' COUNT")
        print("="*60)
        
        # 1. Check all sessions
        sessions = LiveSession.query.all()
        print(f"\n📋 Found {len(sessions)} sessions")
        
        if not sessions:
            print("❌ No sessions found! Create a session first.")
            return
        
        for s in sessions:
            print(f"  Session {s.id}: '{s.topic}' → Status: {s.status}")
        
        # 2. Update status to 'live'
        print("\n📝 Updating all sessions to 'live'...")
        for s in sessions:
            s.status = 'live'
            if not s.start_time:
                s.start_time = datetime.now()
        
        db.session.commit()
        
        # 3. Verify
        live_count = LiveSession.query.filter_by(status='live').count()
        print(f"\n✅ Live sessions now: {live_count}")
        
        # 4. Show all live sessions
        live_sessions = LiveSession.query.filter_by(status='live').all()
        if live_sessions:
            print("\n🔴 LIVE SESSIONS:")
            for s in live_sessions:
                print(f"  - {s.topic} ({s.batch.course.title})")
        else:
            print("❌ No live sessions found")
        
        print("\n" + "="*60)
        print("✅ Now restart your app and check dashboard!")
        print("="*60)

if __name__ == '__main__':
    fix_live_now()