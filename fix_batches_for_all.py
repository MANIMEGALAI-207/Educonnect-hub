from app import app, db, Course, Batch
from datetime import datetime, timedelta

def fix_all_batches():
    with app.app_context():
        print("="*50)
        print("📅 CREATING BATCHES FOR ALL COURSES")
        print("="*50)
        
        # Get all courses
        courses = Course.query.all()
        
        if not courses:
            print("❌ No courses found!")
            return
        
        print(f"\n📚 Found {len(courses)} courses")
        
        created = 0
        for course in courses:
            # Check if batch exists
            existing = Batch.query.filter_by(course_id=course.id).first()
            if existing:
                print(f"  ⏭️ Batch exists for: {course.title}")
                continue
            
            # Create batch
            batch = Batch(
                course_id=course.id,
                batch_name=f"Batch A - {course.title[:20]}",
                start_date=datetime.now() + timedelta(days=1),
                end_date=datetime.now() + timedelta(days=30),
                schedule_time="Mon/Wed/Fri 10:00 AM",
                max_students=30,
                status="upcoming"
            )
            db.session.add(batch)
            db.session.commit()
            created += 1
            print(f"  ✅ Batch created for: {course.title} ({course.trainer.name})")
        
        print("\n" + "="*50)
        print(f"🎉 {created} batches created successfully!")
        print("="*50)
        
        # Show all batches
        print("\n📋 All Batches:")
        batches = Batch.query.all()
        for b in batches:
            print(f"  - {b.batch_name} → {b.course.title} ({b.course.trainer.name})")

if __name__ == '__main__':
    fix_all_batches()