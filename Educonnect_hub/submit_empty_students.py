# submit_empty_students.py
from app import app, db, User, Assignment, AssignmentSubmission
from datetime import datetime, timedelta
import os
import random

with app.app_context():
    print("\n🚀 SUBMITTING ASSIGNMENTS FOR EMPTY STUDENTS")
    print("="*60)
    
    # Create folder if not exists
    folder = 'static/uploads/submissions'
    os.makedirs(folder, exist_ok=True)
    
    # Students to fix
    students_to_fix = {
        'Vaisak': {
            'course': 'Node.js Backend Development',
            'files': [
                ('node_basics.txt', 'Node.js Assignment 1: HTTP Server\n\nconst http = require("http");\n\nconst server = http.createServer((req, res) => {\n  res.writeHead(200, {"Content-Type": "text/plain"});\n  res.end("Hello Node.js!");\n});\n\nserver.listen(3000, () => {\n  console.log("Server running on port 3000");\n});'),
                ('node_express.txt', 'Node.js Assignment 2: Express\n\nconst express = require("express");\nconst app = express();\n\napp.get("/", (req, res) => {\n  res.send("Hello Express!");\n});\n\napp.listen(3000, () => {\n  console.log("Server started on port 3000");\n});'),
                ('node_middleware.txt', 'Node.js Assignment 3: Middleware\n\nconst express = require("express");\nconst app = express();\n\napp.use((req, res, next) => {\n  console.log("Middleware executed");\n  next();\n});\n\napp.get("/", (req, res) => {\n  res.send("Hello World");\n});\n\napp.listen(3000);')
            ]
        },
        'Dharun': {
            'course': 'Java',
            'files': [
                ('java_basics.txt', 'Java Assignment 1: Basics\n\npublic class Main {\n  public static void main(String[] args) {\n    System.out.println("Hello Java!");\n    \n    int num1 = 10;\n    int num2 = 20;\n    int sum = num1 + num2;\n    System.out.println("Sum: " + sum);\n  }\n}'),
                ('java_oop.txt', 'Java Assignment 2: OOP\n\nclass Student {\n  String name;\n  int age;\n  \n  Student(String name, int age) {\n    this.name = name;\n    this.age = age;\n  }\n  \n  void display() {\n    System.out.println("Name: " + name + ", Age: " + age);\n  }\n}\n\npublic class Main {\n  public static void main(String[] args) {\n    Student s1 = new Student("Alice", 20);\n    s1.display();\n  }\n}'),
                ('java_collections.txt', 'Java Assignment 3: Collections\n\nimport java.util.*;\n\npublic class Main {\n  public static void main(String[] args) {\n    List<String> names = new ArrayList<>();\n    names.add("John");\n    names.add("Jane");\n    names.add("Bob");\n    \n    for (String name : names) {\n      System.out.println(name);\n    }\n  }\n}')
            ]
        }
    }
    
    total_submissions = 0
    
    for student_name, data in students_to_fix.items():
        print(f"\n👤 {student_name}")
        
        # Find student
        student = User.query.filter_by(name=student_name, role='student').first()
        if not student:
            print(f"  ❌ Student not found: {student_name}")
            continue
        
        # Find course
        from app import Course
        course = Course.query.filter_by(title=data['course']).first()
        if not course:
            print(f"  ❌ Course not found: {data['course']}")
            continue
        
        print(f"  📚 Course: {data['course']}")
        
        # Create files
        for filename, content in data['files']:
            filepath = os.path.join(folder, filename)
            with open(filepath, 'w') as f:
                f.write(content)
            print(f"  ✅ Created file: {filename}")
        
        # Get assignments for this course
        assignments = Assignment.query.filter_by(course_id=course.id).all()
        if not assignments:
            print(f"  ❌ No assignments found for: {data['course']}")
            continue
        
        print(f"  📝 Found {len(assignments)} assignments")
        
        # Submit assignments
        for i, assignment in enumerate(assignments[:len(data['files'])]):
            # Check if already submitted
            existing = AssignmentSubmission.query.filter_by(
                assignment_id=assignment.id,
                student_id=student.id
            ).first()
            
            if existing:
                print(f"    ℹ️ Already submitted: {assignment.title}")
                continue
            
            # Get file
            filename = data['files'][i % len(data['files'])][0]
            file_path = f'/static/uploads/submissions/{filename}'
            
            # Create submission
            submission = AssignmentSubmission(
                assignment_id=assignment.id,
                student_id=student.id,
                file_url=file_path,
                file_name=filename,
                submitted_at=datetime.now() - timedelta(days=random.randint(1, 5)),
                status='submitted'
            )
            db.session.add(submission)
            print(f"    ✅ Submitted: {assignment.title}")
            total_submissions += 1
    
    db.session.commit()
    print("\n" + "="*60)
    print(f"✅ Total submissions created: {total_submissions}")