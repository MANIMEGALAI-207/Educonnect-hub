from app import app, db, Assignment, Course, User
from datetime import datetime, timedelta

def fix_python():
    with app.app_context():
        print("="*60)
        print("🔧 FIXING PYTHON ASSIGNMENTS")
        print("="*60)

        # ============================================
        # 1. CHECK PYTHON COURSE
        # ============================================
        python_course = Course.query.filter_by(title='Python Programming').first()
        if not python_course:
            # Try alternate name
            python_course = Course.query.filter_by(title='Python Programming Basics').first()
        
        if not python_course:
            print("❌ Python course not found! Creating...")
            madhu = User.query.filter_by(email='madhu@trainer.com').first()
            if madhu:
                python_course = Course(
                    title='Python Programming',
                    description='Learn Python programming from basics to advanced',
                    price=499,
                    category='Programming',
                    trainer_id=madhu.id,
                    is_published=True
                )
                db.session.add(python_course)
                db.session.commit()
                print("✅ Created: Python Programming")
            else:
                print("❌ Madhumitha not found!")
                return

        print(f"\n✅ Python Course: {python_course.title}")

        # ============================================
        # 2. DELETE OLD PYTHON ASSIGNMENTS (if any)
        # ============================================
        old_assignments = Assignment.query.filter_by(course_id=python_course.id).all()
        for a in old_assignments:
            db.session.delete(a)
        db.session.commit()
        print(f"🗑️ Deleted {len(old_assignments)} old Python assignments")

        # ============================================
        # 3. CREATE 5 NEW PYTHON ASSIGNMENTS
        # ============================================
        madhu = User.query.filter_by(email='madhu@trainer.com').first()
        
        python_assignments = [
            ('Python Assignment 1: Basics', '1) Variables & Data types\n2) Conditional statements\n3) Loops and iterations'),
            ('Python Assignment 2: Functions', '1) Function creation\n2) Lambda functions\n3) Map, filter, reduce'),
            ('Python Assignment 3: OOP', '1) Class creation\n2) Inheritance\n3) Polymorphism'),
            ('Python Assignment 4: File Handling', '1) Read/Write text files\n2) CSV operations\n3) JSON handling'),
            ('Python Assignment 5: Modules', '1) NumPy operations\n2) Pandas basics\n3) Matplotlib plotting')
        ]

        print("\n📝 Creating Python Assignments:")
        created = 0
        for i, (title, desc) in enumerate(python_assignments, 1):
            deadline = datetime.now() + timedelta(days=7 * i)
            assignment = Assignment(
                course_id=python_course.id,
                trainer_id=madhu.id if madhu else 1,
                title=title,
                description=desc,
                total_marks=100,
                deadline=deadline
            )
            db.session.add(assignment)
            created += 1
            print(f"  ✅ Created: {title}")

        db.session.commit()

        print("\n" + "="*60)
        print(f"✅ {created} Python assignments created!")
        print("="*60)

        # ============================================
        # 4. SUMMARY OF ALL 6 COURSES
        # ============================================
        print("\n📊 FINAL SUMMARY:")
        all_courses = [
            'Python Programming',
            'React JS - Complete Guide',
            'Node.js Backend Development',
            'Java Programming',
            'Machine Learning Basics',
            'JavaScript Fundamentals'
        ]
        
        total = 0
        for course_title in all_courses:
            course = Course.query.filter_by(title=course_title).first()
            if course:
                count = Assignment.query.filter_by(course_id=course.id).count()
                print(f"  {course_title}: {count} assignments")
                total += count
        
        print("="*60)
        print(f"✅ TOTAL: {total} assignments across all courses")
        print("="*60)
        print("\n🎉 Done! Now run: python app.py")

if __name__ == '__main__':
    fix_python()