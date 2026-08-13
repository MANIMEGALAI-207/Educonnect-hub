from app import app, db, Assignment, Course, User
from datetime import datetime, timedelta

def create_assignments():
    with app.app_context():
        print("="*60)
        print("📝 CREATING 5 ASSIGNMENTS FOR EACH OF 6 COURSES")
        print("="*60)

        # ============================================
        # 6 COURSES WITH THEIR TRAINERS
        # ============================================
        courses_data = {
            'Python Programming': {
                'trainer_email': 'madhu@trainer.com',
                'assignments': [
                    {'title': 'Python Assignment 1: Basics', 'desc': '1) Variables & Data types\n2) Conditional statements\n3) Loops and iterations'},
                    {'title': 'Python Assignment 2: Functions', 'desc': '1) Function creation\n2) Lambda functions\n3) Map, filter, reduce'},
                    {'title': 'Python Assignment 3: OOP', 'desc': '1) Class creation\n2) Inheritance\n3) Polymorphism'},
                    {'title': 'Python Assignment 4: File Handling', 'desc': '1) Read/Write text files\n2) CSV operations\n3) JSON handling'},
                    {'title': 'Python Assignment 5: Modules & Libraries', 'desc': '1) NumPy operations\n2) Pandas basics\n3) Matplotlib plotting'}
                ]
            },
            'React JS - Complete Guide': {
                'trainer_email': 'divya@trainer.com',
                'assignments': [
                    {'title': 'React Assignment 1: Components & JSX', 'desc': '1) Create functional component\n2) Use JSX\n3) Pass props'},
                    {'title': 'React Assignment 2: State & Events', 'desc': '1) useState hook\n2) Event handling\n3) Counter app'},
                    {'title': 'React Assignment 3: Forms & Lists', 'desc': '1) Controlled forms\n2) List rendering\n3) Add/Delete items'},
                    {'title': 'React Assignment 4: useEffect & API', 'desc': '1) Fetch API data\n2) Display data\n3) Loading states'},
                    {'title': 'React Assignment 5: Router & Context', 'desc': '1) React Router setup\n2) Multiple pages\n3) Context API'}
                ]
            },
            'Node.js Backend Development': {
                'trainer_email': 'arun@trainer.com',
                'assignments': [
                    {'title': 'Node.js Assignment 1: HTTP Server', 'desc': '1) Create HTTP server\n2) Handle routes\n3) Serve static files'},
                    {'title': 'Node.js Assignment 2: Express & Routing', 'desc': '1) Express setup\n2) GET/POST/PUT/DELETE\n3) Route parameters'},
                    {'title': 'Node.js Assignment 3: Middleware', 'desc': '1) Custom middleware\n2) 404 handling\n3) Error middleware'},
                    {'title': 'Node.js Assignment 4: Database', 'desc': '1) MongoDB connection\n2) CRUD operations\n3) Mongoose schema'},
                    {'title': 'Node.js Assignment 5: Authentication', 'desc': '1) User registration\n2) JWT login\n3) Protected routes'}
                ]
            },
            'Java Programming': {
                'trainer_email': 'abi@trainer.com',
                'assignments': [
                    {'title': 'Java Assignment 1: Basics', 'desc': '1) Add two numbers\n2) Check even/odd\n3) Multiplication table'},
                    {'title': 'Java Assignment 2: OOP', 'desc': '1) Car class\n2) Inheritance\n3) Encapsulation'},
                    {'title': 'Java Assignment 3: Collections', 'desc': '1) ArrayList\n2) HashMap\n3) Sorting arrays'},
                    {'title': 'Java Assignment 4: Exception Handling', 'desc': '1) Try-catch\n2) Custom exception\n3) Finally block'},
                    {'title': 'Java Assignment 5: File I/O', 'desc': '1) Read file\n2) Write file\n3) Serialization'}
                ]
            },
            'Machine Learning Basics': {
                'trainer_email': 'nila@trainer.com',
                'assignments': [
                    {'title': 'ML Assignment 1: Data Preprocessing', 'desc': '1) Load dataset\n2) Handle missing values\n3) Normalize data'},
                    {'title': 'ML Assignment 2: Linear Regression', 'desc': '1) Simple regression\n2) Multiple regression\n3) Model evaluation'},
                    {'title': 'ML Assignment 3: Classification', 'desc': '1) Logistic regression\n2) Decision tree\n3) Confusion matrix'},
                    {'title': 'ML Assignment 4: Clustering', 'desc': '1) K-means\n2) Elbow method\n3) Visualize clusters'},
                    {'title': 'ML Assignment 5: Model Evaluation', 'desc': '1) Cross-validation\n2) Hyperparameter tuning\n3) Model comparison'}
                ]
            },
            'JavaScript Fundamentals': {
                'trainer_email': 'meera@trainer.com',
                'assignments': [
                    {'title': 'JS Assignment 1: Variables & Data Types', 'desc': '1) var, let, const\n2) Strings, Numbers\n3) Arrays and Objects'},
                    {'title': 'JS Assignment 2: Functions & Scope', 'desc': '1) Function declarations\n2) Arrow functions\n3) Closure'},
                    {'title': 'JS Assignment 3: DOM Manipulation', 'desc': '1) Select elements\n2) Event listeners\n3) Create elements'},
                    {'title': 'JS Assignment 4: ES6 Features', 'desc': '1) Destructuring\n2) Spread/Rest\n3) Template literals'},
                    {'title': 'JS Assignment 5: Async Programming', 'desc': '1) Callbacks\n2) Promises\n3) Async/await'}
                ]
            }
        }

        # ============================================
        # CREATE ASSIGNMENTS
        # ============================================
        total_created = 0
        total_skipped = 0

        for course_title, data in courses_data.items():
            # Find course
            course = Course.query.filter_by(title=course_title).first()
            if not course:
                print(f"❌ Course not found: {course_title}")
                continue

            # Find trainer
            trainer = User.query.filter_by(email=data['trainer_email']).first()
            if not trainer:
                print(f"❌ Trainer not found: {data['trainer_email']}")
                continue

            print(f"\n📚 {course_title}")
            print(f"   Trainer: {trainer.name}")
            print("-" * 50)

            for i, assignment_data in enumerate(data['assignments'], 1):
                # Check if assignment exists
                existing = Assignment.query.filter_by(
                    title=assignment_data['title'],
                    course_id=course.id
                ).first()

                if existing:
                    print(f"  ⏭️ Skipped: {assignment_data['title']} (already exists)")
                    total_skipped += 1
                    continue

                # Create assignment
                deadline = datetime.now() + timedelta(days=7 * i)
                assignment = Assignment(
                    course_id=course.id,
                    trainer_id=trainer.id,
                    title=assignment_data['title'],
                    description=assignment_data['desc'],
                    total_marks=100,
                    deadline=deadline
                )
                db.session.add(assignment)
                total_created += 1
                print(f"  ✅ Created: {assignment_data['title']}")

        db.session.commit()

        # ============================================
        # SUMMARY
        # ============================================
        print("\n" + "="*60)
        print("🎉 ASSIGNMENTS CREATED SUCCESSFULLY!")
        print("="*60)
        print(f"✅ Total Created: {total_created}")
        print(f"⏭️ Total Skipped: {total_skipped}")
        print("="*60)

        print("\n📊 SUMMARY BY TRAINER:")
        for course_title, data in courses_data.items():
            trainer = User.query.filter_by(email=data['trainer_email']).first()
            if trainer:
                course = Course.query.filter_by(title=course_title).first()
                if course:
                    count = Assignment.query.filter_by(
                        trainer_id=trainer.id,
                        course_id=course.id
                    ).count()
                    print(f"  {trainer.name} → {course_title}: {count} assignments")

        print("\n" + "="*60)
        print("✅ Now login as any trainer to see assignments!")
        print("="*60)

if __name__ == '__main__':
    create_assignments()