from app import app, db, Assignment, Course, User
from datetime import datetime, timedelta

def create_assignments():
    with app.app_context():
        print("="*60)
        print("📝 CREATING 5 ASSIGNMENTS FOR EACH COURSE (Total 30)")
        print("="*60)

        # ============================================
        # TRAINER EMAILS FOR EACH COURSE
        # ============================================
        course_trainers = {
            'Python Programming': 'madhu@trainer.com',
            'React JS - Complete Guide': 'divya@trainer.com',
            'Node.js Backend Development': 'arun@trainer.com',
            'Java Programming': 'abi@trainer.com',
            'JavaScript Fundamentals': 'meera@trainer.com',
            'Machine Learning Basics': 'nila@trainer.com'
        }

        # ============================================
        # 5 ASSIGNMENTS FOR EACH COURSE
        # ============================================
        all_assignments = {
            'Python Programming': [
                {
                    'title': 'Python Assignment 1: Basics',
                    'description': '1) Write a program to find sum of list elements\n2) Check if a number is prime\n3) Create a Student class with name, roll_no, marks',
                    'total_marks': 100
                },
                {
                    'title': 'Python Assignment 2: Functions',
                    'description': '1) Create a function to find factorial\n2) Create a function to reverse a string\n3) Create a function to check palindrome',
                    'total_marks': 100
                },
                {
                    'title': 'Python Assignment 3: OOP',
                    'description': '1) Create a BankAccount class\n2) Add deposit and withdraw methods\n3) Create inheritance with SavingsAccount',
                    'total_marks': 100
                },
                {
                    'title': 'Python Assignment 4: File Handling',
                    'description': '1) Read a text file and count words\n2) Write data to CSV file\n3) Read and display JSON data',
                    'total_marks': 100
                },
                {
                    'title': 'Python Assignment 5: Modules & Libraries',
                    'description': '1) Use numpy for array operations\n2) Use pandas for data analysis\n3) Create a simple matplotlib graph',
                    'total_marks': 100
                }
            ],
            'React JS - Complete Guide': [
                {
                    'title': 'React Assignment 1: Components & JSX',
                    'description': '1) Create a functional component\n2) Use JSX to render dynamic content\n3) Pass props to child components',
                    'total_marks': 100
                },
                {
                    'title': 'React Assignment 2: State & Events',
                    'description': '1) Use useState hook\n2) Handle onClick events\n3) Create a counter application',
                    'total_marks': 100
                },
                {
                    'title': 'React Assignment 3: Forms & Lists',
                    'description': '1) Create a form with controlled inputs\n2) Display list of items\n3) Add and delete items from list',
                    'total_marks': 100
                },
                {
                    'title': 'React Assignment 4: useEffect & API',
                    'description': '1) Fetch data from API using useEffect\n2) Display data in a component\n3) Handle loading and error states',
                    'total_marks': 100
                },
                {
                    'title': 'React Assignment 5: Router & Context',
                    'description': '1) Set up React Router\n2) Create multiple pages\n3) Use Context API for global state',
                    'total_marks': 100
                }
            ],
            'Node.js Backend Development': [
                {
                    'title': 'Node.js Assignment 1: Basics',
                    'description': '1) Create a simple HTTP server\n2) Handle different routes\n3) Serve static files',
                    'total_marks': 100
                },
                {
                    'title': 'Node.js Assignment 2: Express & Routing',
                    'description': '1) Set up Express server\n2) Create GET, POST, PUT, DELETE routes\n3) Use route parameters',
                    'total_marks': 100
                },
                {
                    'title': 'Node.js Assignment 3: Middleware & Error Handling',
                    'description': '1) Create custom middleware\n2) Handle 404 errors\n3) Implement error handling middleware',
                    'total_marks': 100
                },
                {
                    'title': 'Node.js Assignment 4: Database Integration',
                    'description': '1) Connect to MongoDB\n2) Create CRUD operations\n3) Use Mongoose schema',
                    'total_marks': 100
                },
                {
                    'title': 'Node.js Assignment 5: Authentication & JWT',
                    'description': '1) Implement user registration\n2) Login with JWT token\n3) Protect routes with middleware',
                    'total_marks': 100
                }
            ],
            'Java Programming': [
                {
                    'title': 'Java Assignment 1: Basics',
                    'description': '1) Write a program to add two numbers\n2) Check if a number is even or odd\n3) Print multiplication table',
                    'total_marks': 100
                },
                {
                    'title': 'Java Assignment 2: OOP Concepts',
                    'description': '1) Create a Car class with attributes\n2) Create inheritance with Vehicle class\n3) Implement encapsulation',
                    'total_marks': 100
                },
                {
                    'title': 'Java Assignment 3: Arrays & Collections',
                    'description': '1) Sort an array of integers\n2) Use ArrayList for dynamic data\n3) Use HashMap for key-value pairs',
                    'total_marks': 100
                },
                {
                    'title': 'Java Assignment 4: Exception Handling',
                    'description': '1) Handle arithmetic exceptions\n2) Create custom exception\n3) Use try-catch-finally blocks',
                    'total_marks': 100
                },
                {
                    'title': 'Java Assignment 5: File I/O',
                    'description': '1) Read a text file\n2) Write data to a file\n3) Serialize and deserialize objects',
                    'total_marks': 100
                }
            ],
            'JavaScript Fundamentals': [
                {
                    'title': 'JS Assignment 1: Variables & Data Types',
                    'description': '1) Use var, let, const\n2) Work with strings, numbers, booleans\n3) Create arrays and objects',
                    'total_marks': 100
                },
                {
                    'title': 'JS Assignment 2: Functions & Scope',
                    'description': '1) Create function declarations and expressions\n2) Use arrow functions\n3) Understand closure and scope',
                    'total_marks': 100
                },
                {
                    'title': 'JS Assignment 3: DOM Manipulation',
                    'description': '1) Select elements using DOM methods\n2) Add event listeners\n3) Create and append new elements',
                    'total_marks': 100
                },
                {
                    'title': 'JS Assignment 4: ES6 Features',
                    'description': '1) Use destructuring\n2) Use spread and rest operators\n3) Use template literals and promises',
                    'total_marks': 100
                },
                {
                    'title': 'JS Assignment 5: Async Programming',
                    'description': '1) Use callbacks\n2) Use promises\n3) Use async/await\n4) Fetch data from API',
                    'total_marks': 100
                }
            ],
            'Machine Learning Basics': [
                {
                    'title': 'ML Assignment 1: Data Preprocessing',
                    'description': '1) Load dataset using pandas\n2) Handle missing values\n3) Normalize and scale data\n4) Split data into train/test',
                    'total_marks': 100
                },
                {
                    'title': 'ML Assignment 2: Linear Regression',
                    'description': '1) Implement linear regression from scratch\n2) Use sklearn for linear regression\n3) Evaluate using MSE and R2 score',
                    'total_marks': 100
                },
                {
                    'title': 'ML Assignment 3: Classification',
                    'description': '1) Implement logistic regression\n2) Use decision tree classifier\n3) Evaluate accuracy and confusion matrix',
                    'total_marks': 100
                },
                {
                    'title': 'ML Assignment 4: Clustering',
                    'description': '1) Implement K-means clustering\n2) Use elbow method to find K\n3) Visualize clusters',
                    'total_marks': 100
                },
                {
                    'title': 'ML Assignment 5: Model Evaluation',
                    'description': '1) Use cross-validation\n2) Implement hyperparameter tuning\n3) Compare different models',
                    'total_marks': 100
                }
            ]
        }

        # ============================================
        # CREATE ASSIGNMENTS
        # ============================================
        total_created = 0
        total_skipped = 0

        for course_title, assignments in all_assignments.items():
            course = Course.query.filter_by(title=course_title).first()
            if not course:
                print(f"❌ Course not found: {course_title}")
                continue

            trainer_email = course_trainers.get(course_title)
            trainer = User.query.filter_by(email=trainer_email).first()
            if not trainer:
                print(f"⚠️ Trainer not found for {course_title}, using default")
                trainer = User.query.filter_by(role='trainer').first()

            print(f"\n📚 {course_title}:")
            print("-" * 40)

            for i, data in enumerate(assignments, 1):
                existing = Assignment.query.filter_by(
                    title=data['title'],
                    course_id=course.id
                ).first()

                if existing:
                    print(f"  ⏭️ Assignment {i} already exists: {data['title']}")
                    total_skipped += 1
                    continue

                deadline = datetime.now() + timedelta(days=7 * i)  # Different deadline for each

                assignment = Assignment(
                    course_id=course.id,
                    trainer_id=trainer.id,
                    title=data['title'],
                    description=data['description'],
                    total_marks=data['total_marks'],
                    deadline=deadline
                )
                db.session.add(assignment)
                total_created += 1
                print(f"  ✅ Created Assignment {i}: {data['title']}")

        db.session.commit()

        print("\n" + "="*60)
        print(f"✅ TOTAL: {total_created} assignments created successfully!")
        print(f"⏭️ Skipped: {total_skipped} assignments (already exist)")
        print("="*60)

if __name__ == '__main__':
    create_assignments()