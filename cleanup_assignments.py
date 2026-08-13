from app import app, db, Assignment, Course

def cleanup():
    with app.app_context():
        print("="*60)
        print("🧹 CLEANING UP ASSIGNMENTS - KEEP ONLY 5 PER COURSE")
        print("="*60)

        # ============================================
        # DEFINE WHICH 5 TO KEEP FOR EACH COURSE
        # ============================================
        keep_titles = {
            'Python Programming': [
                'Python Assignment 1: Basics',
                'Python Assignment 2: Functions',
                'Python Assignment 3: OOP',
                'Python Assignment 4: File Handling',
                'Python Assignment 5: Modules'
            ],
            'React JS - Complete Guide': [
                'React Assignment 1: Components',
                'React Assignment 2: State & Events',
                'React Assignment 3: Forms & Lists',
                'React Assignment 4: useEffect & API',
                'React Assignment 5: Router'
            ],
            'Node.js Backend Development': [
                'Node.js Assignment 1: HTTP Server',
                'Node.js Assignment 2: Express',
                'Node.js Assignment 3: Middleware',
                'Node.js Assignment 4: Database',
                'Node.js Assignment 5: Authentication'
            ],
            'Java Programming': [
                'Java Assignment 1: Basics',
                'Java Assignment 2: OOP',
                'Java Assignment 3: Collections',
                'Java Assignment 4: Exception',
                'Java Assignment 5: File I/O'
            ],
            'Machine Learning Basics': [
                'ML Assignment 1: Preprocessing',
                'ML Assignment 2: Linear Regression',
                'ML Assignment 3: Classification',
                'ML Assignment 4: Clustering',
                'ML Assignment 5: Evaluation'
            ],
            'JavaScript Fundamentals': [
                'JS Assignment 1: Variables',
                'JS Assignment 2: Functions',
                'JS Assignment 3: DOM',
                'JS Assignment 4: ES6',
                'JS Assignment 5: Async'
            ]
        }

        # ============================================
        # CLEAN UP EACH COURSE
        # ============================================
        total_deleted = 0

        for course_title, titles_to_keep in keep_titles.items():
            course = Course.query.filter_by(title=course_title).first()
            if not course:
                print(f"❌ Course not found: {course_title}")
                continue

            # Get all assignments for this course
            all_assignments = Assignment.query.filter_by(course_id=course.id).all()
            print(f"\n📚 {course_title}: {len(all_assignments)} assignments")

            deleted = 0
            for assignment in all_assignments:
                if assignment.title not in titles_to_keep:
                    db.session.delete(assignment)
                    deleted += 1
                    print(f"  🗑️ Deleted: {assignment.title}")

            total_deleted += deleted
            if deleted == 0:
                print(f"  ✅ Already has correct {len(all_assignments)} assignments")

        db.session.commit()

        print("\n" + "="*60)
        print(f"✅ Total deleted: {total_deleted} assignments")
        print("="*60)

        # ============================================
        # FINAL SUMMARY
        # ============================================
        print("\n📊 FINAL SUMMARY:")
        for course_title in keep_titles.keys():
            course = Course.query.filter_by(title=course_title).first()
            if course:
                count = Assignment.query.filter_by(course_id=course.id).count()
                print(f"  {course_title}: {count} assignments")

        print("\n" + "="*60)
        print("✅ DONE! Now run: python app.py")
        print("="*60)

if __name__ == '__main__':
    cleanup()