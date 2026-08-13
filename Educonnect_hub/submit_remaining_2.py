# submit_remaining_2.py
from app import app, db, User, Course, Assignment, AssignmentSubmission
from datetime import datetime, timedelta
import os
import random

with app.app_context():
    print("\n🚀 SUBMITTING REMAINING 2 ASSIGNMENTS")
    print("="*60)
    
    # Create folder if not exists
    folder = 'static/uploads/submissions'
    os.makedirs(folder, exist_ok=True)
    
    # Course wise content for remaining assignments
    course_content = {
        'React JS - Complete Guide': [
            ('react_props.txt', 'React Props Assignment\n\nfunction Props(props) {\n  return <h1>{props.title}</h1>\n}\n\nexport default Props;'),
            ('react_hooks.txt', 'React Hooks Assignment\n\nimport React, { useState, useEffect } from "react";\n\nfunction Hooks() {\n  const [count, setCount] = useState(0);\n  \n  useEffect(() => {\n    console.log("Effect ran");\n  }, [count]);\n  \n  return <button onClick={() => setCount(count+1)}>{count}</button>;\n}\n\nexport default Hooks;')
        ],
        'Node.js Backend Development': [
            ('node_api.txt', 'Node.js API Assignment\n\nconst express = require("express");\nconst app = express();\n\napp.use(express.json());\n\nconst users = [\n  { id: 1, name: "John" },\n  { id: 2, name: "Jane" }\n];\n\napp.get("/api/users", (req, res) => {\n  res.json(users);\n});\n\napp.post("/api/users", (req, res) => {\n  const user = req.body;\n  users.push(user);\n  res.json(user);\n});\n\napp.listen(3000);'),
            ('node_database.txt', 'Node.js Database Assignment\n\nconst mongoose = require("mongoose");\n\nmongoose.connect("mongodb://localhost:27017/mydb", {\n  useNewUrlParser: true,\n  useUnifiedTopology: true\n});\n\nconst UserSchema = new mongoose.Schema({\n  name: String,\n  email: String\n});\n\nconst User = mongoose.model("User", UserSchema);\n\nasync function createUser() {\n  const user = new User({ name: "John", email: "john@email.com" });\n  await user.save();\n  console.log("User saved");\n}\n\ncreateUser();')
        ],
        'Java': [
            ('java_exceptions.txt', 'Java Exception Handling Assignment\n\npublic class Main {\n  public static void main(String[] args) {\n    try {\n      int result = 10 / 0;\n      System.out.println(result);\n    } catch (ArithmeticException e) {\n      System.out.println("Cannot divide by zero!");\n    } finally {\n      System.out.println("Finally block executed");\n    }\n  }\n}'),
            ('java_io.txt', 'Java File I/O Assignment\n\nimport java.io.*;\n\npublic class Main {\n  public static void main(String[] args) {\n    try {\n      FileWriter writer = new FileWriter("output.txt");\n      writer.write("Hello Java File I/O!");\n      writer.close();\n      \n      FileReader reader = new FileReader("output.txt");\n      BufferedReader br = new BufferedReader(reader);\n      String line = br.readLine();\n      System.out.println(line);\n      br.close();\n    } catch (IOException e) {\n      System.out.println("Error: " + e);\n    }\n  }\n}')
        ],
        'Machine Learning': [
            ('ml_clustering.txt', 'ML Clustering Assignment\n\nfrom sklearn.cluster import KMeans\nimport numpy as np\n\n# Sample data\nX = np.array([[1, 2], [1, 4], [1, 0], [10, 2], [10, 4], [10, 0]])\n\n# K-Means clustering\nkmeans = KMeans(n_clusters=2, random_state=0)\nkmeans.fit(X)\n\nprint("Cluster centers:")\nprint(kmeans.cluster_centers_)\nprint("Labels:")\nprint(kmeans.labels_)'),
            ('ml_nn.txt', 'ML Neural Networks Assignment\n\nimport tensorflow as tf\nfrom tensorflow import keras\n\n# Simple neural network\nmodel = keras.Sequential([\n    keras.layers.Dense(64, activation="relu", input_shape=(10,)),\n    keras.layers.Dense(32, activation="relu"),\n    keras.layers.Dense(1, activation="sigmoid")\n])\n\nmodel.compile(\n    optimizer="adam",\n    loss="binary_crossentropy",\n    metrics=["accuracy"]\n)\n\nprint("Model created successfully!")\nprint(model.summary())')
        ],
        'JavaScript Fundamentals': [
            ('js_dom.txt', 'JS DOM Assignment\n\n// DOM Manipulation\nconst button = document.getElementById("myButton");\nconst heading = document.getElementById("myHeading");\n\nbutton.addEventListener("click", function() {\n  heading.textContent = "Button Clicked!";\n  heading.style.color = "red";\n});\n\n// Create new element\nconst newDiv = document.createElement("div");\nnewDiv.textContent = "New element created!";\ndocument.body.appendChild(newDiv);\n\nconsole.log("DOM manipulation complete");'),
            ('js_es6.txt', 'JS ES6 Assignment\n\n// ES6 Features\n\n// Arrow functions\nconst greet = (name) => `Hello ${name}`;\nconsole.log(greet("John"));\n\n// Template literals\nconst age = 25;\nconst message = `I am ${age} years old`;\nconsole.log(message);\n\n// Destructuring\nconst person = { name: "Alice", age: 30 };\nconst { name, age: personAge } = person;\nconsole.log(name, personAge);\n\n// Spread operator\nconst arr1 = [1, 2, 3];\nconst arr2 = [4, 5, 6];\nconst combined = [...arr1, ...arr2];\nconsole.log(combined);\n\n// Classes\nclass Student {\n  constructor(name, grade) {\n    this.name = name;\n    this.grade = grade;\n  }\n  \n  display() {\n    console.log(`${this.name} - Grade: ${this.grade}`);\n  }\n}\n\nconst s1 = new Student("Bob", "A");\ns1.display();')
        ]
    }
    
    total_submissions = 0
    
    for course_title, files in course_content.items():
        print(f"\n📚 {course_title}")
        
        # Find course
        course = Course.query.filter_by(title=course_title).first()
        if not course:
            print(f"  ❌ Course not found: {course_title}")
            continue
        
        # Get assignments
        assignments = Assignment.query.filter_by(course_id=course.id).all()
        if not assignments:
            print(f"  ❌ No assignments found")
            continue
        
        print(f"  📝 Found {len(assignments)} assignments")
        
        # Create files
        for filename, content in files:
            filepath = os.path.join(folder, filename)
            if not os.path.exists(filepath):
                with open(filepath, 'w') as f:
                    f.write(content)
                print(f"  ✅ Created file: {filename}")
        
        # Get students
        from app import Enrollment
        enrollments = Enrollment.query.filter_by(course_id=course.id).all()
        
        for enrollment in enrollments:
            student = User.query.get(enrollment.student_id)
            if not student:
                continue
            
            print(f"  👤 {student.name}")
            
            # Submit only assignments 4 and 5 (index 3 and 4)
            for i in [3, 4]:  # 4th and 5th assignments
                if i >= len(assignments):
                    print(f"    ⚠️ Assignment {i+1} not found")
                    continue
                
                assignment = assignments[i]
                
                # Check if already submitted
                existing = AssignmentSubmission.query.filter_by(
                    assignment_id=assignment.id,
                    student_id=student.id
                ).first()
                
                if existing:
                    print(f"    ℹ️ Already submitted: {assignment.title}")
                    continue
                
                # Get file
                file_index = i - 3  # 0 for 4th, 1 for 5th
                if file_index >= len(files):
                    continue
                    
                filename = files[file_index][0]
                file_path = f'/static/uploads/submissions/{filename}'
                
                # Create submission
                submission = AssignmentSubmission(
                    assignment_id=assignment.id,
                    student_id=student.id,
                    file_url=file_path,
                    file_name=filename,
                    submitted_at=datetime.now() - timedelta(days=random.randint(1, 3)),
                    status='submitted'
                )
                db.session.add(submission)
                print(f"    ✅ Submitted: {assignment.title}")
                total_submissions += 1
    
    db.session.commit()
    print("\n" + "="*60)
    print(f"✅ Total submissions created: {total_submissions}")