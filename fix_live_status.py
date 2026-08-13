from app import app, db, LiveSession
from datetime import datetime

def fix_live_status():
    with app.app_context():
        print("="*50)
        print("🔴 FIXING LIVE STATUS")
        print("="*50)
        
        # Check all sessions
        sessions = LiveSession.query.all()
        print(f"\n📋 Total sessions: {len(sessions)}")
        
        for s in sessions:
            print(f"  {s.id}: {s.topic} → Status: {s.status}")
        
        # Update to live
        print("\n📝 Updating all sessions to 'live'...")
        for s in sessions:
            s.status = 'live'
            if not s.start_time:
                s.start_time = datetime.now()
        
        db.session.commit()
        
        # Verify
        live_count = LiveSession.query.filter_by(status='live').count()
        print(f"\n✅ Live sessions now: {live_count}")
        
        print("\n📌 Now 'Live Now' will show correctly!")
        print("="*50)

if __name__ == '__main__':
    fix_live_status()