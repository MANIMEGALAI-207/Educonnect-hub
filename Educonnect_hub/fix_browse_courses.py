from app import app, db, Course, Batch

def fix_browse():
    with app.app_context():
        print("="*50)
        print("📚 FIXING BROWSE COURSES")
        print("="*50)
        
        # 1. Check all courses
        courses = Course.query.all()
        print(f"\nTotal courses found: {len(courses)}")
        
        if not courses:
            print("❌ No courses found! Please run fix_all.py first.")
            return
        
        # 2. Publish all courses
        print("\n📚 Publishing all courses...")
        for c in courses:
            c.is_published = True
            db.session.commit()
            print(f"  ✅ Published: {c.title}")
        
        # 3. Check batches
        print("\n📅 Checking batches...")
        for c in courses:
            batch = Batch.query.filter_by(course_id=c.id).first()
            if not batch:
                from datetime import datetime, timedelta
                batch = Batch(
                    course_id=c.id,
                    batch_name=f"Batch A - {c.title[:20]}",
                    start_date=datetime.now() + timedelta(days=1),
                    end_date=datetime.now() + timedelta(days=30),
                    schedule_time="Mon/Wed/Fri 10:00 AM",
                    max_students=30,
                    status="upcoming"
                )
                db.session.add(batch)
                db.session.commit()
                print(f"  ✅ Batch created for: {c.title}")
            else:
                print(f"  ⏭️ Batch exists for: {c.title}")
        
        # 4. Summary
        published = Course.query.filter_by(is_published=True).all()
        print(f"\n📚 Published Courses: {len(published)}")
        for c in published:
            print(f"  - {c.title} (₹{c.price})")
        
        print("\n" + "="*50)
        print("🎉 FIX COMPLETE!")
        print("🔑 Login as student: jaya@student.com / password123")
        print("📚 Go to 'Browse Courses' to see the courses!")
        print("="*50)

if __name__ == '__main__':
    fix_browse()