from app import app, db, Assignment, Course, User
from datetime import datetime, timedelta

def fix_all():
    with app.app_context():
        print("="*60)
        print("🔧 COMPLETE FIX - ALL 6 COURSES & ASSIGNMENTS")
        print("="*60)

        # ============================================
        # 1. CREATE MISSING COURSES
        # ============================================
        courses_to_create = [
            ('Java Programming', 'abi@trainer.com', 'Learn Java programming from basics to advanced'),
            ('Machine Learning Basics', 'nila@trainer.com', 'Learn Machine Learning from scratch')
        ]

        print("\n📚 CREATING MISSING COURSES:")
        for title, email, desc in courses_to_create:
            course = Course.query.filter_by(title=title).first()
            if course:
                print(f"  ✅ {title} already exists")
                continue
            
            trainer = User.query.filter_by(email=email).first()
            if trainer:
                course = Course(
                    title=title,
                    description=desc,
                    price=499,
                    category='General',
                    trainer_id=trainer.id,
                    is_published=True
                )
                db.session.add(course)
                db.session.commit()
                print(f"  ✅ Created: {title}")

        # ============================================
        # 2. CREATE ASSIGNMENTS FOR ALL 6 COURSES
        # ============================================
        all_assignments = {
            'Python Programming': {
                'trainer': 'madhu@trainer.com',
                'assignments': [
                    ('Python Assignment 1: Basics', '1) Variables & Data types\n2) Conditional statements\n3) Loops'),
                    ('Python Assignment 2: Functions', '1) Function creation\n2) Lambda\n3) Map, filter, reduce'),
                    ('Python Assignment 3: OOP', '1) Class creation\n2) Inheritance\n3) Polymorphism'),
                    ('Python Assignment 4: File Handling', '1) Read/Write files\n2) CSV\n3) JSON'),
                    ('Python Assignment 5: Modules', '1) NumPy\n2) Pandas\n3) Matplotlib')
                ]
            },
            'React JS - Complete Guide': {
                'trainer': 'divya@trainer.com',
                'assignments': [
                    ('React Assignment 1: Components', '1) Functional components\n2) JSX\n3) Props'),
                    ('React Assignment 2: State & Events', '1) useState\n2) Events\n3) Counter'),
                    ('React Assignment 3: Forms & Lists', '1) Controlled forms\n2) Lists\n3) Add/Delete'),
                    ('React Assignment 4: useEffect & API', '1) Fetch API\n2) Display data\n3) Loading'),
                    ('React Assignment 5: Router', '1) React Router\n2) Pages\n3) Context API')
                ]
            },
            'Node.js Backend Development': {
                'trainer': 'arun@trainer.com',
                'assignments': [
                    ('Node.js Assignment 1: HTTP Server', '1) HTTP server\n2) Routes\n3) Static files'),
                    ('Node.js Assignment 2: Express', '1) Express setup\n2) CRUD routes\n3) Params'),
                    ('Node.js Assignment 3: Middleware', '1) Custom middleware\n2) 404\n3) Error handling'),
                    ('Node.js Assignment 4: Database', '1) MongoDB\n2) CRUD\n3) Mongoose'),
                    ('Node.js Assignment 5: JWT', '1) Register\n2) Login\n3) Protected routes')
                ]
            },
            'Java Programming': {
                'trainer': 'abi@trainer.com',
                'assignments': [
                    ('Java Assignment 1: Basics', '1) Add numbers\n2) Even/Odd\n3) Multiplication table'),
                    ('Java Assignment 2: OOP', '1) Car class\n2) Inheritance\n3) Encapsulation'),
                    ('Java Assignment 3: Collections', '1) ArrayList\n2) HashMap\n3) Sorting'),
                    ('Java Assignment 4: Exception', '1) Try-catch\n2) Custom exception\n3) Finally'),
                    ('Java Assignment 5: File I/O', '1) Read file\n2) Write file\n3) Serialization')
                ]
            },
            'Machine Learning Basics': {
                'trainer': 'nila@trainer.com',
                'assignments': [
                    ('ML Assignment 1: Preprocessing', '1) Load dataset\n2) Missing values\n3) Normalize'),
                    ('ML Assignment 2: Linear Regression', '1) Simple regression\n2) Multiple\n3) Evaluation'),
                    ('ML Assignment 3: Classification', '1) Logistic\n2) Decision tree\n3) Confusion matrix'),
                    ('ML Assignment 4: Clustering', '1) K-means\n2) Elbow\n3) Visualize'),
                    ('ML Assignment 5: Evaluation', '1) Cross-validation\n2) Hyperparameter\n3) Comparison')
                ]
            },
            'JavaScript Fundamentals': {
                'trainer': 'meera@trainer.com',
                'assignments': [
                    ('JS Assignment 1: Variables', '1) var, let, const\n2) Strings, Numbers\n3) Arrays, Objects'),
                    ('JS Assignment 2: Functions', '1) Function declarations\n2) Arrow\n3) Closure'),
                    ('JS Assignment 3: DOM', '1) Select elements\n2) Events\n3) Create elements'),
                    ('JS Assignment 4: ES6', '1) Destructuring\n2) Spread/Rest\n3) Template literals'),
                    ('JS Assignment 5: Async', '1) Callbacks\n2) Promises\n3) Async/await')
                ]
            }
        }

        print("\n📝 CREATING ASSIGNMENTS:")
        total_created = 0

        for course_title, data in all_assignments.items():
            course = Course.query.filter_by(title=course_title).first()
            if not course:
                print(f"  ❌ Course not found: {course_title}")
                continue

            trainer = User.query.filter_by(email=data['trainer']).first()
            if not trainer:
                print(f"  ❌ Trainer not found: {data['trainer']}")
                continue

            print(f"\n  📚 {course_title} → {trainer.name}")

            for i, (title, desc) in enumerate(data['assignments'], 1):
                existing = Assignment.query.filter_by(title=title, course_id=course.id).first()
                if existing:
                    print(f"    ⏭️ {title} (already exists)")
                    continue

                deadline = datetime.now() + timedelta(days=7 * i)
                assignment = Assignment(
                    course_id=course.id,
                    trainer_id=trainer.id,
                    title=title,
                    description=desc,
                    total_marks=100,
                    deadline=deadline
                )
                db.session.add(assignment)
                total_created += 1
                print(f"    ✅ Created: {title}")

        db.session.commit()

        print("\n" + "="*60)
        print(f"✅ {total_created} new assignments created!")
        print("="*60)

        print("\n📊 FINAL SUMMARY:")
        for course_title in all_assignments.keys():
            course = Course.query.filter_by(title=course_title).first()
            if course:
                count = Assignment.query.filter_by(course_id=course.id).count()
                print(f"  {course_title}: {count} assignments")

        print("\n" + "="*60)
        print("✅ DONE! Now run: python app.py")
        print("="*60)

if __name__ == '__main__':
    fix_all()