# create_all_quiz_questions.py
from app import app, db, Course, Quiz, QuizQuestion, User
from datetime import datetime

with app.app_context():
    print("\n🚀 CREATING 15 MCQ QUESTIONS FOR ALL COURSES")
    print("="*60)
    
    # Get all courses
    courses = Course.query.all()
    
    # Quiz data for each course
    quiz_data = {
        'Python': {
            'title': 'Python Programming Quiz',
            'description': 'Test your Python programming knowledge',
            'questions': [
                {
                    'question': 'What is the correct way to create a function in Python?',
                    'options': ['def myFunction():', 'function myFunction():', 'create myFunction():', 'new myFunction():'],
                    'answer': 'A'
                },
                {
                    'question': 'Which of the following is NOT a Python data type?',
                    'options': ['int', 'float', 'char', 'string'],
                    'answer': 'C'
                },
                {
                    'question': 'What is the output of print(2**3)?',
                    'options': ['6', '8', '9', '5'],
                    'answer': 'B'
                },
                {
                    'question': 'Which keyword is used to define a class in Python?',
                    'options': ['class', 'def', 'function', 'object'],
                    'answer': 'A'
                },
                {
                    'question': 'What is the correct syntax for a for loop in Python?',
                    'options': ['for i in range(5):', 'for i=0 to 5:', 'for (i=0; i<5; i++)', 'foreach i in range(5):'],
                    'answer': 'A'
                },
                {
                    'question': 'Which method is used to add an item to a list?',
                    'options': ['add()', 'insert()', 'append()', 'push()'],
                    'answer': 'C'
                },
                {
                    'question': 'What is the output of len("Hello")?',
                    'options': ['4', '5', '6', '3'],
                    'answer': 'B'
                },
                {
                    'question': 'Which operator is used for exponentiation in Python?',
                    'options': ['^', '**', 'pow()', 'exp()'],
                    'answer': 'B'
                },
                {
                    'question': 'What is the correct way to check if a key exists in a dictionary?',
                    'options': ['if key in dict', 'if dict.has_key(key)', 'if key exists in dict', 'if dict.contains(key)'],
                    'answer': 'A'
                },
                {
                    'question': 'Which function is used to get user input in Python?',
                    'options': ['input()', 'get()', 'scan()', 'read()'],
                    'answer': 'A'
                },
                {
                    'question': 'What is the output of bool(0)?',
                    'options': ['True', 'False', 'Error', 'None'],
                    'answer': 'B'
                },
                {
                    'question': 'Which keyword is used to exit a loop prematurely?',
                    'options': ['stop', 'exit', 'break', 'continue'],
                    'answer': 'C'
                },
                {
                    'question': 'What is the correct way to open a file in Python?',
                    'options': ['open("file.txt")', 'file.open("file.txt")', 'open_file("file.txt")', 'File("file.txt")'],
                    'answer': 'A'
                },
                {
                    'question': 'Which library is used for data analysis in Python?',
                    'options': ['NumPy', 'pandas', 'Matplotlib', 'Scikit-learn'],
                    'answer': 'B'
                },
                {
                    'question': 'What is the output of "Hello" + "World"?',
                    'options': ['Hello World', 'HelloWorld', 'Hello+World', 'Hello World'],
                    'answer': 'B'
                }
            ]
        },
        'React JS - Complete Guide': {
            'title': 'React JS Quiz',
            'description': 'Test your React JS knowledge',
            'questions': [
                {
                    'question': 'What is React?',
                    'options': ['A JavaScript library', 'A programming language', 'A database', 'A server'],
                    'answer': 'A'
                },
                {
                    'question': 'Which hook is used for state management in functional components?',
                    'options': ['useState', 'useEffect', 'useContext', 'useReducer'],
                    'answer': 'A'
                },
                {
                    'question': 'What is JSX?',
                    'options': ['JavaScript XML', 'JavaScript Extension', 'Java XML', 'JavaScript XHTML'],
                    'answer': 'A'
                },
                {
                    'question': 'Which method is used to render a React component?',
                    'options': ['ReactDOM.render()', 'React.render()', 'DOM.render()', 'render()'],
                    'answer': 'A'
                },
                {
                    'question': 'What is the correct way to create a component in React?',
                    'options': ['function MyComponent()', 'class MyComponent', 'component MyComponent', 'new MyComponent'],
                    'answer': 'A'
                },
                {
                    'question': 'Which hook is used for side effects in React?',
                    'options': ['useState', 'useEffect', 'useContext', 'useReducer'],
                    'answer': 'B'
                },
                {
                    'question': 'What is props in React?',
                    'options': ['Properties passed to components', 'Private state', 'Global variables', 'CSS styles'],
                    'answer': 'A'
                },
                {
                    'question': 'Which method is used to update state in class components?',
                    'options': ['setState', 'updateState', 'changeState', 'modifyState'],
                    'answer': 'A'
                },
                {
                    'question': 'What is the virtual DOM?',
                    'options': ['A lightweight copy of the DOM', 'The actual DOM', 'A database', 'A server'],
                    'answer': 'A'
                },
                {
                    'question': 'Which hook is used to access context in React?',
                    'options': ['useState', 'useEffect', 'useContext', 'useReducer'],
                    'answer': 'C'
                },
                {
                    'question': 'What is the correct way to handle events in React?',
                    'options': ['onClick={handleClick}', 'onclick="handleClick"', 'click={handleClick}', 'on-click={handleClick}'],
                    'answer': 'A'
                },
                {
                    'question': 'What is the purpose of key prop in lists?',
                    'options': ['To identify unique items', 'To style items', 'To sort items', 'To filter items'],
                    'answer': 'A'
                },
                {
                    'question': 'Which method is called when a component is mounted?',
                    'options': ['componentDidMount', 'componentWillMount', 'componentMounted', 'onMount'],
                    'answer': 'A'
                },
                {
                    'question': 'What is the correct way to pass data to a child component?',
                    'options': ['Using props', 'Using state', 'Using context', 'Using global variables'],
                    'answer': 'A'
                },
                {
                    'question': 'What is React Router used for?',
                    'options': ['Navigation in React apps', 'State management', 'API calls', 'Styling'],
                    'answer': 'A'
                }
            ]
        },
        'Node.js Backend Development': {
            'title': 'Node.js Quiz',
            'description': 'Test your Node.js knowledge',
            'questions': [
                {
                    'question': 'What is Node.js?',
                    'options': ['A JavaScript runtime', 'A programming language', 'A database', 'A web framework'],
                    'answer': 'A'
                },
                {
                    'question': 'Which module is used to create a server in Node.js?',
                    'options': ['http', 'https', 'server', 'net'],
                    'answer': 'A'
                },
                {
                    'question': 'What is NPM?',
                    'options': ['Node Package Manager', 'Node Programming Module', 'Node Project Manager', 'Node Protocol Manager'],
                    'answer': 'A'
                },
                {
                    'question': 'Which method is used to read a file in Node.js?',
                    'options': ['fs.readFile()', 'fs.read()', 'file.read()', 'read.file()'],
                    'answer': 'A'
                },
                {
                    'question': 'What is Express.js?',
                    'options': ['A web framework for Node.js', 'A database', 'A programming language', 'A testing tool'],
                    'answer': 'A'
                },
                {
                    'question': 'Which method is used to handle GET requests in Express?',
                    'options': ['app.get()', 'app.post()', 'app.use()', 'app.route()'],
                    'answer': 'A'
                },
                {
                    'question': 'What is middleware in Express?',
                    'options': ['Functions that have access to request and response', 'A database', 'A frontend library', 'A testing framework'],
                    'answer': 'A'
                },
                {
                    'question': 'Which module is used for URL parsing in Node.js?',
                    'options': ['url', 'path', 'querystring', 'http'],
                    'answer': 'A'
                },
                {
                    'question': 'What is the purpose of package.json?',
                    'options': ['To manage project dependencies', 'To style the app', 'To configure the database', 'To write tests'],
                    'answer': 'A'
                },
                {
                    'question': 'Which method is used to install dependencies in Node.js?',
                    'options': ['npm install', 'npm add', 'npm get', 'npm download'],
                    'answer': 'A'
                },
                {
                    'question': 'What is the event loop in Node.js?',
                    'options': ['A mechanism for handling asynchronous operations', 'A loop for iterating over arrays', 'A database connection', 'A server configuration'],
                    'answer': 'A'
                },
                {
                    'question': 'Which method is used to handle POST requests in Express?',
                    'options': ['app.post()', 'app.get()', 'app.put()', 'app.delete()'],
                    'answer': 'A'
                },
                {
                    'question': 'What is the purpose of module.exports?',
                    'options': ['To export functions and objects', 'To import modules', 'To write tests', 'To style the app'],
                    'answer': 'A'
                },
                {
                    'question': 'Which method is used to write a file in Node.js?',
                    'options': ['fs.writeFile()', 'fs.write()', 'file.write()', 'write.file()'],
                    'answer': 'A'
                },
                {
                    'question': 'What is the purpose of the process object in Node.js?',
                    'options': ['To get information about the current process', 'To manage the database', 'To render views', 'To handle HTTP requests'],
                    'answer': 'A'
                }
            ]
        },
        'Java': {
            'title': 'Java Programming Quiz',
            'description': 'Test your Java programming knowledge',
            'questions': [
                {
                    'question': 'What is the entry point of a Java program?',
                    'options': ['public static void main(String[] args)', 'public void main()', 'static void main()', 'void main()'],
                    'answer': 'A'
                },
                {
                    'question': 'Which keyword is used to define a class in Java?',
                    'options': ['class', 'interface', 'enum', 'struct'],
                    'answer': 'A'
                },
                {
                    'question': 'What is OOP in Java?',
                    'options': ['Object Oriented Programming', 'Open Operation Protocol', 'Object Operation Processing', 'Open Object Programming'],
                    'answer': 'A'
                },
                {
                    'question': 'Which keyword is used for inheritance in Java?',
                    'options': ['extends', 'implements', 'inherits', 'super'],
                    'answer': 'A'
                },
                {
                    'question': 'What is the size of int in Java?',
                    'options': ['4 bytes', '2 bytes', '8 bytes', '16 bytes'],
                    'answer': 'A'
                },
                {
                    'question': 'Which keyword is used to create an object in Java?',
                    'options': ['new', 'create', 'object', 'instance'],
                    'answer': 'A'
                },
                {
                    'question': 'What is polymorphism in Java?',
                    'options': ['Many forms of objects', 'Single form of objects', 'No form of objects', 'Abstract forms'],
                    'answer': 'A'
                },
                {
                    'question': 'Which method is used to start a thread in Java?',
                    'options': ['start()', 'run()', 'begin()', 'execute()'],
                    'answer': 'A'
                },
                {
                    'question': 'What is the purpose of the final keyword in Java?',
                    'options': ['To make a variable constant', 'To make a variable changeable', 'To make a variable private', 'To make a variable public'],
                    'answer': 'A'
                },
                {
                    'question': 'Which package is imported by default in Java?',
                    'options': ['java.lang', 'java.util', 'java.io', 'java.awt'],
                    'answer': 'A'
                },
                {
                    'question': 'What is an interface in Java?',
                    'options': ['A blueprint for classes', 'A class implementation', 'A method', 'A variable'],
                    'answer': 'A'
                },
                {
                    'question': 'Which keyword is used to handle exceptions in Java?',
                    'options': ['try-catch', 'try-except', 'handle-catch', 'catch-finally'],
                    'answer': 'A'
                },
                {
                    'question': 'What is the purpose of the super keyword in Java?',
                    'options': ['To refer to the parent class', 'To refer to the current class', 'To refer to the child class', 'To refer to the object'],
                    'answer': 'A'
                },
                {
                    'question': 'What is the size of boolean in Java?',
                    'options': ['1 bit', '1 byte', '2 bytes', '4 bytes'],
                    'answer': 'A'
                },
                {
                    'question': 'Which method is used to compare two strings in Java?',
                    'options': ['equals()', 'compare()', 'match()', 'isEqual()'],
                    'answer': 'A'
                }
            ]
        },
        'Machine Learning': {
            'title': 'Machine Learning Quiz',
            'description': 'Test your Machine Learning knowledge',
            'questions': [
                {
                    'question': 'What is Machine Learning?',
                    'options': ['A subset of AI', 'A programming language', 'A database', 'A web framework'],
                    'answer': 'A'
                },
                {
                    'question': 'What is supervised learning?',
                    'options': ['Learning with labeled data', 'Learning with unlabeled data', 'Learning with no data', 'Learning with random data'],
                    'answer': 'A'
                },
                {
                    'question': 'What is the purpose of training data?',
                    'options': ['To teach the model', 'To test the model', 'To validate the model', 'To deploy the model'],
                    'answer': 'A'
                },
                {
                    'question': 'What is overfitting?',
                    'options': ['Model performs well on training data but poorly on new data', 'Model performs poorly on training data', 'Model performs well on all data', 'Model has no errors'],
                    'answer': 'A'
                },
                {
                    'question': 'What is the difference between regression and classification?',
                    'options': ['Regression predicts continuous values, classification predicts categories', 'Regression predicts categories, classification predicts continuous values', 'Both are the same', 'Neither is used in ML'],
                    'answer': 'A'
                },
                {
                    'question': 'Which library is used for machine learning in Python?',
                    'options': ['Scikit-learn', 'TensorFlow', 'PyTorch', 'All of the above'],
                    'answer': 'D'
                },
                {
                    'question': 'What is a neural network?',
                    'options': ['A series of algorithms that recognize patterns', 'A type of database', 'A programming language', 'A web framework'],
                    'answer': 'A'
                },
                {
                    'question': 'What is the purpose of a loss function?',
                    'options': ['To measure how well the model performs', 'To train the model', 'To test the model', 'To deploy the model'],
                    'answer': 'A'
                },
                {
                    'question': 'What is cross-validation?',
                    'options': ['A technique for evaluating model performance', 'A type of data', 'A programming method', 'A web framework'],
                    'answer': 'A'
                },
                {
                    'question': 'What is the difference between AI and ML?',
                    'options': ['AI is broader, ML is a subset of AI', 'ML is broader, AI is a subset of ML', 'Both are the same', 'Neither is related'],
                    'answer': 'A'
                },
                {
                    'question': 'What is a support vector machine?',
                    'options': ['A supervised learning algorithm', 'An unsupervised learning algorithm', 'A reinforcement learning algorithm', 'A deep learning algorithm'],
                    'answer': 'A'
                },
                {
                    'question': 'What is the purpose of feature scaling?',
                    'options': ['To normalize the data', 'To increase the data', 'To decrease the data', 'To remove the data'],
                    'answer': 'A'
                },
                {
                    'question': 'What is classification?',
                    'options': ['A type of supervised learning', 'A type of unsupervised learning', 'A type of reinforcement learning', 'A type of deep learning'],
                    'answer': 'A'
                },
                {
                    'question': 'What is the purpose of a confusion matrix?',
                    'options': ['To evaluate classification models', 'To train models', 'To test models', 'To deploy models'],
                    'answer': 'A'
                },
                {
                    'question': 'What is the difference between training and testing data?',
                    'options': ['Training data teaches the model, testing data evaluates it', 'Training data evaluates the model, testing data teaches it', 'Both are the same', 'Neither is used in ML'],
                    'answer': 'A'
                }
            ]
        },
        'JavaScript Fundamentals': {
            'title': 'JavaScript Fundamentals Quiz',
            'description': 'Test your JavaScript fundamentals knowledge',
            'questions': [
                {
                    'question': 'What is JavaScript?',
                    'options': ['A programming language for web development', 'A database', 'A web server', 'A styling language'],
                    'answer': 'A'
                },
                {
                    'question': 'Which keyword is used to declare a variable in JavaScript?',
                    'options': ['let', 'var', 'const', 'All of the above'],
                    'answer': 'D'
                },
                {
                    'question': 'What is the correct syntax for a function in JavaScript?',
                    'options': ['function myFunction() {}', 'def myFunction() {}', 'func myFunction() {}', 'create myFunction() {}'],
                    'answer': 'A'
                },
                {
                    'question': 'What is a closure in JavaScript?',
                    'options': ['A function that remembers its lexical scope', 'A type of loop', 'A conditional statement', 'A data structure'],
                    'answer': 'A'
                },
                {
                    'question': 'Which method is used to add an element to an array in JavaScript?',
                    'options': ['push()', 'add()', 'insert()', 'append()'],
                    'answer': 'A'
                },
                {
                    'question': 'What is the purpose of the this keyword in JavaScript?',
                    'options': ['To refer to the current object', 'To refer to the parent object', 'To refer to the child object', 'To refer to the global object'],
                    'answer': 'A'
                },
                {
                    'question': 'What is an arrow function in JavaScript?',
                    'options': ['A shorter syntax for writing functions', 'A type of loop', 'A data structure', 'A conditional statement'],
                    'answer': 'A'
                },
                {
                    'question': 'Which method is used to iterate over an array in JavaScript?',
                    'options': ['forEach()', 'map()', 'filter()', 'All of the above'],
                    'answer': 'D'
                },
                {
                    'question': 'What is a promise in JavaScript?',
                    'options': ['An object representing the eventual completion of an asynchronous operation', 'A type of function', 'A data structure', 'A conditional statement'],
                    'answer': 'A'
                },
                {
                    'question': 'What is the difference between == and === in JavaScript?',
                    'options': ['== compares values, === compares values and types', '== compares types, === compares values', 'Both are the same', 'Neither is used in JavaScript'],
                    'answer': 'A'
                },
                {
                    'question': 'Which keyword is used to handle exceptions in JavaScript?',
                    'options': ['try-catch', 'try-except', 'handle-catch', 'catch-finally'],
                    'answer': 'A'
                },
                {
                    'question': 'What is the purpose of the map() method in JavaScript?',
                    'options': ['To create a new array with the results of calling a function on every element', 'To filter an array', 'To reduce an array', 'To sort an array'],
                    'answer': 'A'
                },
                {
                    'question': 'What is a callback function in JavaScript?',
                    'options': ['A function passed as an argument to another function', 'A type of loop', 'A data structure', 'A conditional statement'],
                    'answer': 'A'
                },
                {
                    'question': 'Which method is used to convert a JSON string to an object in JavaScript?',
                    'options': ['JSON.parse()', 'JSON.stringify()', 'JSON.convert()', 'JSON.toObject()'],
                    'answer': 'A'
                },
                {
                    'question': 'What is the purpose of the filter() method in JavaScript?',
                    'options': ['To create a new array with elements that pass a test', 'To transform an array', 'To reduce an array', 'To sort an array'],
                    'answer': 'A'
                }
            ]
        }
    }
    
    total_quizzes = 0
    total_questions = 0
    
    for course in courses:
        print(f"\n📚 Processing: {course.title}")
        
        # Get quiz data for this course
        quiz_info = quiz_data.get(course.title)
        if not quiz_info:
            print(f"  ⚠️ No quiz data for {course.title}")
            continue
        
        # Find trainer for this course
        trainer = User.query.get(course.trainer_id)
        if not trainer:
            print(f"  ❌ Trainer not found for {course.title}")
            continue
        
        # Check if quiz already exists
        existing_quiz = Quiz.query.filter_by(course_id=course.id).first()
        if existing_quiz:
            print(f"  ℹ️ Quiz already exists for {course.title}")
            # Delete existing questions
            QuizQuestion.query.filter_by(quiz_id=existing_quiz.id).delete()
            # Update quiz details
            existing_quiz.title = quiz_info['title']
            existing_quiz.description = quiz_info['description']
            existing_quiz.total_marks = 75  # 15 questions * 5 marks
            db.session.commit()
            quiz = existing_quiz
            print(f"  ✅ Updated quiz: {quiz.title}")
        else:
            # Create new quiz
            quiz = Quiz(
                course_id=course.id,
                trainer_id=trainer.id,
                title=quiz_info['title'],
                description=quiz_info['description'],
                total_marks=75,
                duration_minutes=15
            )
            db.session.add(quiz)
            db.session.commit()
            print(f"  ✅ Created quiz: {quiz.title}")
            total_quizzes += 1
        
        # Add questions
        questions_added = 0
        for q_data in quiz_info['questions']:
            question = QuizQuestion(
                quiz_id=quiz.id,
                question=q_data['question'],
                option_a=q_data['options'][0],
                option_b=q_data['options'][1],
                option_c=q_data['options'][2] if len(q_data['options']) > 2 else '',
                option_d=q_data['options'][3] if len(q_data['options']) > 3 else '',
                correct_answer=q_data['answer'],
                marks=10
            )
            db.session.add(question)
            questions_added += 1
            total_questions += 1
        
        db.session.commit()
        print(f"  ✅ Added {questions_added} questions")
    
    print("\n" + "="*60)
    print(f"📊 Summary:")
    print(f"  Total Quizzes Created: {total_quizzes}")
    print(f"  Total Questions Added: {total_questions}")
    print("="*60)