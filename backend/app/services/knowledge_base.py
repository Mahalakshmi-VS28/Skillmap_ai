"""
SkillMap AI - Career Knowledge Base
Contains comprehensive data about career paths, required skills, learning resources,
assessment questions, and project recommendations.
"""

CAREER_SKILLS = {
    "AI/ML Engineer": {
        "description": "Build machine learning models and AI systems for real-world applications.",
        "required_skills": {
            "Python": {"weight": 10, "min_level": 70, "category": "core"},
            "Machine Learning": {"weight": 10, "min_level": 75, "category": "core"},
            "Deep Learning": {"weight": 9, "min_level": 65, "category": "core"},
            "Data Science": {"weight": 8, "min_level": 60, "category": "core"},
            "TensorFlow/PyTorch": {"weight": 8, "min_level": 60, "category": "tools"},
            "Mathematics/Statistics": {"weight": 7, "min_level": 70, "category": "foundation"},
            "SQL": {"weight": 6, "min_level": 50, "category": "tools"},
            "NumPy/Pandas": {"weight": 7, "min_level": 65, "category": "tools"},
            "Data Visualization": {"weight": 5, "min_level": 50, "category": "tools"},
            "Computer Vision": {"weight": 6, "min_level": 50, "category": "specialization"},
            "NLP": {"weight": 6, "min_level": 50, "category": "specialization"},
            "Git": {"weight": 5, "min_level": 50, "category": "foundation"},
            "Cloud Platforms": {"weight": 5, "min_level": 40, "category": "tools"},
        },
        "avg_salary": "₹8-25 LPA",
        "job_growth": "35% (2024-2034)",
        "top_companies": ["Google", "Microsoft", "OpenAI", "Amazon", "Meta"],
    },

    "Full Stack Developer": {
        "description": "Design and build complete web applications — both frontend and backend.",
        "required_skills": {
            "JavaScript": {"weight": 10, "min_level": 75, "category": "core"},
            "React.js": {"weight": 9, "min_level": 70, "category": "core"},
            "Node.js": {"weight": 8, "min_level": 65, "category": "core"},
            "HTML/CSS": {"weight": 8, "min_level": 70, "category": "foundation"},
            "Python": {"weight": 6, "min_level": 50, "category": "tools"},
            "SQL": {"weight": 7, "min_level": 60, "category": "foundation"},
            "REST APIs": {"weight": 8, "min_level": 65, "category": "core"},
            "Git": {"weight": 7, "min_level": 60, "category": "foundation"},
            "MongoDB": {"weight": 6, "min_level": 50, "category": "tools"},
            "TypeScript": {"weight": 7, "min_level": 55, "category": "tools"},
            "Docker": {"weight": 5, "min_level": 40, "category": "tools"},
            "Cloud Platforms": {"weight": 5, "min_level": 40, "category": "tools"},
        },
        "avg_salary": "₹6-20 LPA",
        "job_growth": "25% (2024-2034)",
        "top_companies": ["Infosys", "TCS", "Wipro", "Flipkart", "Zomato"],
    },

    "Data Analyst": {
        "description": "Transform raw data into meaningful insights for business decisions.",
        "required_skills": {
            "SQL": {"weight": 10, "min_level": 80, "category": "core"},
            "Python": {"weight": 8, "min_level": 60, "category": "core"},
            "Data Visualization": {"weight": 9, "min_level": 75, "category": "core"},
            "Excel/Sheets": {"weight": 7, "min_level": 70, "category": "tools"},
            "NumPy/Pandas": {"weight": 8, "min_level": 65, "category": "tools"},
            "Mathematics/Statistics": {"weight": 8, "min_level": 70, "category": "foundation"},
            "Power BI/Tableau": {"weight": 7, "min_level": 60, "category": "tools"},
            "Machine Learning": {"weight": 5, "min_level": 40, "category": "tools"},
            "Data Science": {"weight": 6, "min_level": 50, "category": "tools"},
            "Git": {"weight": 4, "min_level": 40, "category": "foundation"},
        },
        "avg_salary": "₹5-15 LPA",
        "job_growth": "23% (2024-2034)",
        "top_companies": ["Deloitte", "KPMG", "Amazon", "Swiggy", "Paytm"],
    },

    "Python Developer": {
        "description": "Build scalable applications, automation scripts, and APIs using Python.",
        "required_skills": {
            "Python": {"weight": 10, "min_level": 85, "category": "core"},
            "Django/Flask/FastAPI": {"weight": 9, "min_level": 70, "category": "core"},
            "SQL": {"weight": 7, "min_level": 60, "category": "foundation"},
            "REST APIs": {"weight": 8, "min_level": 65, "category": "core"},
            "Git": {"weight": 7, "min_level": 60, "category": "foundation"},
            "NumPy/Pandas": {"weight": 6, "min_level": 50, "category": "tools"},
            "Docker": {"weight": 5, "min_level": 40, "category": "tools"},
            "HTML/CSS": {"weight": 5, "min_level": 40, "category": "foundation"},
            "JavaScript": {"weight": 4, "min_level": 35, "category": "tools"},
            "Cloud Platforms": {"weight": 5, "min_level": 40, "category": "tools"},
            "Testing/pytest": {"weight": 6, "min_level": 50, "category": "tools"},
        },
        "avg_salary": "₹5-18 LPA",
        "job_growth": "20% (2024-2034)",
        "top_companies": ["Razorpay", "CRED", "BrowserStack", "Freshworks", "Zoho"],
    },

    "Cybersecurity Analyst": {
        "description": "Protect systems and networks from cyber threats and vulnerabilities.",
        "required_skills": {
            "Networking": {"weight": 10, "min_level": 80, "category": "core"},
            "Linux/Unix": {"weight": 9, "min_level": 75, "category": "core"},
            "Python": {"weight": 7, "min_level": 55, "category": "tools"},
            "SQL": {"weight": 6, "min_level": 50, "category": "foundation"},
            "Security Fundamentals": {"weight": 10, "min_level": 80, "category": "core"},
            "Ethical Hacking": {"weight": 8, "min_level": 60, "category": "core"},
            "SIEM Tools": {"weight": 7, "min_level": 55, "category": "tools"},
            "Cloud Security": {"weight": 6, "min_level": 50, "category": "specialization"},
            "Cryptography": {"weight": 7, "min_level": 55, "category": "foundation"},
            "Incident Response": {"weight": 7, "min_level": 55, "category": "core"},
        },
        "avg_salary": "₹6-22 LPA",
        "job_growth": "32% (2024-2034)",
        "top_companies": ["Cisco", "IBM", "Palo Alto Networks", "ISRO", "DRDO"],
    },

    "Cloud Engineer": {
        "description": "Design and manage cloud infrastructure and deployments.",
        "required_skills": {
            "Cloud Platforms": {"weight": 10, "min_level": 80, "category": "core"},
            "Linux/Unix": {"weight": 8, "min_level": 70, "category": "core"},
            "Docker": {"weight": 9, "min_level": 70, "category": "core"},
            "Kubernetes": {"weight": 8, "min_level": 60, "category": "core"},
            "Networking": {"weight": 7, "min_level": 60, "category": "foundation"},
            "Python": {"weight": 6, "min_level": 50, "category": "tools"},
            "Git": {"weight": 7, "min_level": 60, "category": "foundation"},
            "CI/CD": {"weight": 7, "min_level": 55, "category": "tools"},
            "SQL": {"weight": 5, "min_level": 40, "category": "tools"},
            "Security Fundamentals": {"weight": 6, "min_level": 50, "category": "tools"},
            "Infrastructure as Code": {"weight": 7, "min_level": 55, "category": "tools"},
        },
        "avg_salary": "₹7-28 LPA",
        "job_growth": "28% (2024-2034)",
        "top_companies": ["AWS", "Google Cloud", "Microsoft Azure", "Accenture", "TCS"],
    },
}

ALL_SKILLS = [
    "Python", "JavaScript", "Java", "C++", "C", "HTML/CSS", "React.js", "Node.js",
    "SQL", "Machine Learning", "Deep Learning", "Data Science", "NumPy/Pandas",
    "TensorFlow/PyTorch", "Data Visualization", "Git", "Docker", "Kubernetes",
    "Cloud Platforms", "REST APIs", "MongoDB", "TypeScript", "Django/Flask/FastAPI",
    "Mathematics/Statistics", "Linux/Unix", "Networking", "Security Fundamentals",
    "Ethical Hacking", "SIEM Tools", "Cloud Security", "Cryptography", "Incident Response",
    "Computer Vision", "NLP", "Power BI/Tableau", "Excel/Sheets", "Testing/pytest",
    "Infrastructure as Code", "CI/CD",
]

ASSESSMENT_QUESTIONS = {
    "Python": [
        {
            "id": 1, "question": "What is the output of: `print(type([]))`?",
            "options": ["<class 'list'>", "<class 'array'>", "<class 'tuple'>", "<class 'dict'>"],
            "answer": 0, "difficulty": "beginner"
        },
        {
            "id": 2, "question": "Which of the following is used to handle exceptions in Python?",
            "options": ["try/except", "if/else", "begin/rescue", "throw/catch"],
            "answer": 0, "difficulty": "beginner"
        },
        {
            "id": 3, "question": "What does the `*args` parameter do in a Python function?",
            "options": [
                "Accepts any number of keyword arguments",
                "Accepts any number of positional arguments",
                "Multiplies function arguments",
                "Creates a pointer argument"
            ],
            "answer": 1, "difficulty": "intermediate"
        },
        {
            "id": 4, "question": "What is a Python list comprehension for squares of [1,2,3,4]?",
            "options": [
                "[x**2 for x in range(1,5)]",
                "[x^2 for x in [1,2,3,4]]",
                "map(lambda x: x**2, range(4))",
                "{x: x**2 for x in range(4)}"
            ],
            "answer": 0, "difficulty": "intermediate"
        },
        {
            "id": 5, "question": "Which data structure in Python guarantees unique elements?",
            "options": ["list", "tuple", "set", "dict"],
            "answer": 2, "difficulty": "beginner"
        },
        {
            "id": 6, "question": "What is a decorator in Python?",
            "options": [
                "A function that modifies another function",
                "A design pattern for UI elements",
                "A Python class method",
                "A module for styling code"
            ],
            "answer": 0, "difficulty": "intermediate"
        },
        {
            "id": 7, "question": "What is the GIL (Global Interpreter Lock) in CPython?",
            "options": [
                "A lock that prevents multiple threads from executing Python bytecodes simultaneously",
                "A security feature that encrypts Python files",
                "A garbage collector mechanism",
                "A system for importing global modules"
            ],
            "answer": 0, "difficulty": "advanced"
        },
        {
            "id": 8, "question": "What does `yield` do in a Python function?",
            "options": [
                "Returns a value and exits the function",
                "Creates a generator that lazily produces values",
                "Pauses execution permanently",
                "Imports a module lazily"
            ],
            "answer": 1, "difficulty": "intermediate"
        },
    ],
    "JavaScript": [
        {
            "id": 1, "question": "What is the output of: `typeof null`?",
            "options": ["'null'", "'undefined'", "'object'", "'boolean'"],
            "answer": 2, "difficulty": "beginner"
        },
        {
            "id": 2, "question": "Which method adds an element to the end of an array?",
            "options": ["push()", "pop()", "shift()", "unshift()"],
            "answer": 0, "difficulty": "beginner"
        },
        {
            "id": 3, "question": "What is a Promise in JavaScript?",
            "options": [
                "A synchronous data request",
                "An object representing eventual completion of async operation",
                "A design pattern for closures",
                "A type of JavaScript array"
            ],
            "answer": 1, "difficulty": "intermediate"
        },
        {
            "id": 4, "question": "What does `===` do in JavaScript?",
            "options": [
                "Loose equality (type coercion allowed)",
                "Strict equality (no type coercion)",
                "Assignment operator",
                "Bitwise comparison"
            ],
            "answer": 1, "difficulty": "beginner"
        },
        {
            "id": 5, "question": "What is event bubbling in JavaScript?",
            "options": [
                "Events propagating from child to parent elements",
                "Events propagating from parent to child elements",
                "Creating animated UI effects",
                "Async event handling"
            ],
            "answer": 0, "difficulty": "intermediate"
        },
        {
            "id": 6, "question": "What does the `bind()` method do?",
            "options": [
                "Creates a new function with `this` bound to a specified object",
                "Connects to a database",
                "Merges two arrays",
                "Removes event listeners"
            ],
            "answer": 0, "difficulty": "intermediate"
        },
        {
            "id": 7, "question": "What is the difference between `let`, `const`, and `var`?",
            "options": [
                "They are identical",
                "`var` is function-scoped; `let`/`const` are block-scoped; `const` cannot be reassigned",
                "`const` is fastest, `var` is slowest",
                "`let` is for numbers, `const` for strings"
            ],
            "answer": 1, "difficulty": "beginner"
        },
        {
            "id": 8, "question": "What is the purpose of `async/await` in JavaScript?",
            "options": [
                "To run code synchronously in parallel",
                "To write asynchronous code in a synchronous-looking style",
                "To speed up JavaScript execution",
                "To replace callback functions with loops"
            ],
            "answer": 1, "difficulty": "intermediate"
        },
    ],
    "Machine Learning": [
        {
            "id": 1, "question": "What is supervised learning?",
            "options": [
                "Learning from labeled data with known outputs",
                "Learning without any data",
                "Learning from rewards and penalties",
                "Learning by clustering similar data"
            ],
            "answer": 0, "difficulty": "beginner"
        },
        {
            "id": 2, "question": "What is overfitting in machine learning?",
            "options": [
                "When a model performs well on training data but poorly on new data",
                "When a model is too simple to learn patterns",
                "When training takes too long",
                "When the dataset is too large"
            ],
            "answer": 0, "difficulty": "beginner"
        },
        {
            "id": 3, "question": "Which algorithm is used for classification problems?",
            "options": [
                "Linear Regression",
                "K-Means Clustering",
                "Random Forest",
                "PCA"
            ],
            "answer": 2, "difficulty": "intermediate"
        },
        {
            "id": 4, "question": "What does the learning rate control in gradient descent?",
            "options": [
                "The size of steps taken towards the minimum",
                "The number of training examples",
                "The complexity of the model",
                "The speed of data loading"
            ],
            "answer": 0, "difficulty": "intermediate"
        },
        {
            "id": 5, "question": "What is cross-validation?",
            "options": [
                "Validating a model on multiple datasets simultaneously",
                "Evaluating model performance by splitting data into multiple folds",
                "Combining multiple models for better accuracy",
                "A type of neural network layer"
            ],
            "answer": 1, "difficulty": "intermediate"
        },
        {
            "id": 6, "question": "What is the vanishing gradient problem?",
            "options": [
                "Gradients become extremely small during backpropagation, stopping learning in early layers",
                "The model forgets training data",
                "Gradients grow too large causing instability",
                "The loss function reaches zero"
            ],
            "answer": 0, "difficulty": "advanced"
        },
        {
            "id": 7, "question": "What is a confusion matrix used for?",
            "options": [
                "Visualizing decision boundaries",
                "Evaluating classification model performance (TP, TN, FP, FN)",
                "Plotting feature importance",
                "Visualizing neural network weights"
            ],
            "answer": 1, "difficulty": "intermediate"
        },
        {
            "id": 8, "question": "What is regularization in machine learning?",
            "options": [
                "Normalizing input features",
                "Adding a penalty term to the loss function to prevent overfitting",
                "Increasing model complexity",
                "Sampling more training data"
            ],
            "answer": 1, "difficulty": "intermediate"
        },
    ],
    "SQL": [
        {
            "id": 1, "question": "Which SQL command retrieves data from a table?",
            "options": ["SELECT", "FETCH", "RETRIEVE", "GET"],
            "answer": 0, "difficulty": "beginner"
        },
        {
            "id": 2, "question": "What does `GROUP BY` do in SQL?",
            "options": [
                "Sorts results alphabetically",
                "Groups rows with same values for aggregate functions",
                "Filters rows before grouping",
                "Joins two tables together"
            ],
            "answer": 1, "difficulty": "beginner"
        },
        {
            "id": 3, "question": "What is the difference between INNER JOIN and LEFT JOIN?",
            "options": [
                "INNER returns all rows from left table; LEFT returns only matching rows",
                "INNER returns only matching rows; LEFT returns all from left plus matches from right",
                "They are identical",
                "INNER JOIN is faster"
            ],
            "answer": 1, "difficulty": "intermediate"
        },
        {
            "id": 4, "question": "What is a subquery?",
            "options": [
                "A temporary table alias",
                "A query nested inside another query",
                "A shortcut for joins",
                "An index on a table"
            ],
            "answer": 1, "difficulty": "intermediate"
        },
        {
            "id": 5, "question": "What does `HAVING` do in SQL?",
            "options": [
                "Filters rows before grouping (like WHERE)",
                "Filters groups after GROUP BY",
                "Creates a view",
                "Creates an index"
            ],
            "answer": 1, "difficulty": "intermediate"
        },
        {
            "id": 6, "question": "What is a database index?",
            "options": [
                "A primary key constraint",
                "A data structure that speeds up queries by allowing fast lookups",
                "A foreign key reference",
                "A database backup"
            ],
            "answer": 1, "difficulty": "intermediate"
        },
        {
            "id": 7, "question": "What is a CTE (Common Table Expression)?",
            "options": [
                "A temporary named result set defined with WITH clause",
                "A type of join",
                "A constraint type",
                "A stored procedure shortcut"
            ],
            "answer": 0, "difficulty": "advanced"
        },
        {
            "id": 8, "question": "What does ACID stand for in databases?",
            "options": [
                "Atomicity, Consistency, Isolation, Durability",
                "Accuracy, Concurrency, Integrity, Data",
                "Atomicity, Concurrency, Independence, Distribution",
                "Access, Control, Identity, Distribution"
            ],
            "answer": 0, "difficulty": "advanced"
        },
    ],
    "React.js": [
        {
            "id": 1, "question": "What is JSX in React?",
            "options": [
                "A JavaScript extension that looks like HTML",
                "A Java-based styling language",
                "A jQuery plugin",
                "A REST API format"
            ],
            "answer": 0, "difficulty": "beginner"
        },
        {
            "id": 2, "question": "What does `useState` hook do?",
            "options": [
                "Fetches data from an API",
                "Adds state management to functional components",
                "Creates a new component",
                "Manages global application state"
            ],
            "answer": 1, "difficulty": "beginner"
        },
        {
            "id": 3, "question": "What is the virtual DOM in React?",
            "options": [
                "A lightweight copy of the real DOM used for efficient updates",
                "A database stored in memory",
                "A React hook for DOM manipulation",
                "A server-side rendered component"
            ],
            "answer": 0, "difficulty": "intermediate"
        },
        {
            "id": 4, "question": "When does `useEffect` run by default?",
            "options": [
                "Only on first render",
                "After every render",
                "Only when props change",
                "Only when state changes"
            ],
            "answer": 1, "difficulty": "intermediate"
        },
        {
            "id": 5, "question": "What is prop drilling in React?",
            "options": [
                "Passing props through multiple nested components",
                "A React performance optimization",
                "Lazy loading of components",
                "A type of React hook"
            ],
            "answer": 0, "difficulty": "intermediate"
        },
        {
            "id": 6, "question": "What is React Context used for?",
            "options": [
                "Local component state management",
                "Sharing state across components without prop drilling",
                "Server-side rendering",
                "Component lifecycle management"
            ],
            "answer": 1, "difficulty": "intermediate"
        },
        {
            "id": 7, "question": "What is React.memo used for?",
            "options": [
                "Memoizing component renders to prevent unnecessary re-renders",
                "Storing API responses",
                "Creating refs in functional components",
                "Managing side effects"
            ],
            "answer": 0, "difficulty": "advanced"
        },
        {
            "id": 8, "question": "What is the purpose of keys in React lists?",
            "options": [
                "To style list items differently",
                "Help React identify which items changed, added, or removed",
                "To pass data between components",
                "To create unique IDs for elements"
            ],
            "answer": 1, "difficulty": "beginner"
        },
    ],
    "Data Science": [
        {
            "id": 1, "question": "What is a DataFrame in pandas?",
            "options": [
                "A 2D labeled data structure like a spreadsheet/table",
                "A 1D array of values",
                "A Python dictionary",
                "A database connection"
            ],
            "answer": 0, "difficulty": "beginner"
        },
        {
            "id": 2, "question": "What does EDA stand for in data science?",
            "options": [
                "Exploratory Data Analysis",
                "Extended Data Algorithm",
                "External Data Architecture",
                "Efficient Data Access"
            ],
            "answer": 0, "difficulty": "beginner"
        },
        {
            "id": 3, "question": "How do you handle missing values in a dataset?",
            "options": [
                "Always delete rows with missing values",
                "Use mean/median imputation, forward fill, or model-based imputation depending on context",
                "Replace with zero always",
                "Missing values cannot exist in real datasets"
            ],
            "answer": 1, "difficulty": "intermediate"
        },
        {
            "id": 4, "question": "What is feature engineering?",
            "options": [
                "Selecting hardware for ML training",
                "Creating new features or transforming existing ones to improve model performance",
                "Removing unnecessary features",
                "Engineering the neural network architecture"
            ],
            "answer": 1, "difficulty": "intermediate"
        },
        {
            "id": 5, "question": "What is the difference between correlation and causation?",
            "options": [
                "They mean the same thing",
                "Correlation shows relationship; causation proves one variable causes another",
                "Causation is always stronger than correlation",
                "Correlation implies causation always"
            ],
            "answer": 1, "difficulty": "intermediate"
        },
        {
            "id": 6, "question": "What is a p-value in statistical testing?",
            "options": [
                "The probability of observing results as extreme as observed, assuming null hypothesis is true",
                "The probability the alternative hypothesis is true",
                "The model accuracy percentage",
                "The correlation coefficient"
            ],
            "answer": 0, "difficulty": "advanced"
        },
        {
            "id": 7, "question": "What is the curse of dimensionality?",
            "options": [
                "Having too many training samples",
                "As dimensions increase, data becomes sparse and algorithms perform poorly",
                "When feature scaling fails",
                "When the model has too many parameters"
            ],
            "answer": 1, "difficulty": "advanced"
        },
        {
            "id": 8, "question": "What is PCA (Principal Component Analysis) used for?",
            "options": [
                "Classification of images",
                "Dimensionality reduction while preserving maximum variance",
                "Clustering data points",
                "Computing p-values"
            ],
            "answer": 1, "difficulty": "intermediate"
        },
    ],
    "Git": [
        {
            "id": 1, "question": "What does `git commit` do?",
            "options": [
                "Saves staged changes to the local repository",
                "Pushes changes to remote",
                "Creates a new branch",
                "Merges branches"
            ],
            "answer": 0, "difficulty": "beginner"
        },
        {
            "id": 2, "question": "What is the purpose of `git branch`?",
            "options": [
                "List, create, or delete branches",
                "Connect to remote repository",
                "Revert commits",
                "Stash changes"
            ],
            "answer": 0, "difficulty": "beginner"
        },
        {
            "id": 3, "question": "What is a merge conflict in Git?",
            "options": [
                "When two branches modify the same file lines differently",
                "When a commit is too large",
                "When the remote is unavailable",
                "When branch names are identical"
            ],
            "answer": 0, "difficulty": "intermediate"
        },
        {
            "id": 4, "question": "What does `git rebase` do?",
            "options": [
                "Reapplies commits on top of another base branch",
                "Creates a backup of the repository",
                "Rolls back to a previous commit",
                "Creates a tag"
            ],
            "answer": 0, "difficulty": "advanced"
        },
        {
            "id": 5, "question": "What is a `.gitignore` file?",
            "options": [
                "A file specifying patterns for files Git should not track",
                "A file listing all collaborators",
                "A file with branch merge rules",
                "A log of all commits"
            ],
            "answer": 0, "difficulty": "beginner"
        },
        {
            "id": 6, "question": "What is the difference between `git fetch` and `git pull`?",
            "options": [
                "They are identical",
                "`fetch` downloads changes without merging; `pull` downloads and merges",
                "`pull` is for branches; `fetch` is for tags",
                "`fetch` is slower than `pull`"
            ],
            "answer": 1, "difficulty": "intermediate"
        },
        {
            "id": 7, "question": "What does `git stash` do?",
            "options": [
                "Temporarily saves uncommitted changes so you can switch branches",
                "Deletes uncommitted changes",
                "Creates a commit without a message",
                "Renames a branch"
            ],
            "answer": 0, "difficulty": "intermediate"
        },
        {
            "id": 8, "question": "What is a Git tag?",
            "options": [
                "A label attached to a specific commit, often used for releases",
                "A type of branch",
                "A comment on a commit",
                "A remote repository name"
            ],
            "answer": 0, "difficulty": "beginner"
        },
    ],
    "Docker": [
        {
            "id": 1, "question": "What is a Docker container?",
            "options": [
                "A lightweight, standalone executable package of software",
                "A virtual machine",
                "A database server",
                "A type of web server"
            ],
            "answer": 0, "difficulty": "beginner"
        },
        {
            "id": 2, "question": "What is a Dockerfile?",
            "options": [
                "A script with instructions to build a Docker image",
                "A file for Docker Hub login",
                "A configuration for Docker networking",
                "A Docker log file"
            ],
            "answer": 0, "difficulty": "beginner"
        },
        {
            "id": 3, "question": "What does `docker-compose up` do?",
            "options": [
                "Starts all services defined in docker-compose.yml",
                "Updates Docker to the latest version",
                "Uploads images to Docker Hub",
                "Removes all containers"
            ],
            "answer": 0, "difficulty": "intermediate"
        },
        {
            "id": 4, "question": "What is the difference between a Docker image and a container?",
            "options": [
                "An image is a running instance; a container is a template",
                "An image is a template/blueprint; a container is a running instance of it",
                "They are identical",
                "Images are for production; containers are for development"
            ],
            "answer": 1, "difficulty": "beginner"
        },
        {
            "id": 5, "question": "What is a Docker volume used for?",
            "options": [
                "Persisting data beyond container lifecycle",
                "Increasing container memory",
                "Networking between containers",
                "Building smaller images"
            ],
            "answer": 0, "difficulty": "intermediate"
        },
        {
            "id": 6, "question": "What is a multi-stage Docker build?",
            "options": [
                "Building an image in multiple data centers",
                "Using multiple FROM statements to reduce final image size",
                "Running containers in multiple stages",
                "A Docker Compose configuration"
            ],
            "answer": 1, "difficulty": "advanced"
        },
        {
            "id": 7, "question": "What is the purpose of Docker networking?",
            "options": [
                "Allows containers to communicate with each other and the outside world",
                "Speeds up image builds",
                "Provides container security",
                "Manages container storage"
            ],
            "answer": 0, "difficulty": "intermediate"
        },
        {
            "id": 8, "question": "What command removes all stopped containers?",
            "options": [
                "docker container prune",
                "docker rm all",
                "docker delete stopped",
                "docker clean"
            ],
            "answer": 0, "difficulty": "beginner"
        },
    ],
    "HTML/CSS": [
        {
            "id": 1, "question": "What does CSS stand for?",
            "options": [
                "Cascading Style Sheets",
                "Creative Style System",
                "Computer Style Sheets",
                "Colorful Style Script"
            ],
            "answer": 0, "difficulty": "beginner"
        },
        {
            "id": 2, "question": "Which CSS property controls the spacing between elements?",
            "options": ["margin", "padding", "border", "spacing"],
            "answer": 0, "difficulty": "beginner"
        },
        {
            "id": 3, "question": "What is the CSS Box Model?",
            "options": [
                "A model describing 3D transforms",
                "Content + Padding + Border + Margin that forms the total element space",
                "A layout system for flexbox",
                "A CSS animation system"
            ],
            "answer": 1, "difficulty": "beginner"
        },
        {
            "id": 4, "question": "What is Flexbox used for in CSS?",
            "options": [
                "Adding animations to elements",
                "Creating one-dimensional responsive layouts",
                "Adding 3D transforms",
                "Managing CSS variables"
            ],
            "answer": 1, "difficulty": "intermediate"
        },
        {
            "id": 5, "question": "What is a CSS media query?",
            "options": [
                "A query to fetch images from a server",
                "Rules that apply CSS based on device characteristics like screen width",
                "A way to import CSS files",
                "A JavaScript event listener"
            ],
            "answer": 1, "difficulty": "intermediate"
        },
        {
            "id": 6, "question": "What is the difference between `position: relative` and `position: absolute`?",
            "options": [
                "Relative positions element relative to its normal position; Absolute removes it from document flow and positions relative to nearest positioned ancestor",
                "They are the same",
                "Absolute is relative to the viewport; Relative is relative to the parent",
                "Relative is for animations; Absolute is for fixed elements"
            ],
            "answer": 0, "difficulty": "intermediate"
        },
        {
            "id": 7, "question": "What is CSS Grid?",
            "options": [
                "A table layout system",
                "A two-dimensional layout system for rows and columns",
                "A CSS animation framework",
                "A system for managing CSS variables"
            ],
            "answer": 1, "difficulty": "intermediate"
        },
        {
            "id": 8, "question": "What does `z-index` control in CSS?",
            "options": [
                "The zoom level of an element",
                "The stacking order of positioned elements",
                "The spacing between elements",
                "The element's opacity"
            ],
            "answer": 1, "difficulty": "beginner"
        },
    ],
    "Deep Learning": [
        {
            "id": 1, "question": "What is a neural network?",
            "options": [
                "A biological brain simulation",
                "A computational model inspired by the brain, with interconnected nodes",
                "A type of database",
                "A graph algorithm"
            ],
            "answer": 1, "difficulty": "beginner"
        },
        {
            "id": 2, "question": "What is backpropagation?",
            "options": [
                "Forward pass through a neural network",
                "Algorithm for computing gradients by propagating errors backward through the network",
                "A type of activation function",
                "A regularization technique"
            ],
            "answer": 1, "difficulty": "intermediate"
        },
        {
            "id": 3, "question": "What is a convolutional neural network (CNN) primarily used for?",
            "options": ["Text generation", "Image recognition and processing", "Time series forecasting", "Reinforcement learning"],
            "answer": 1, "difficulty": "intermediate"
        },
        {
            "id": 4, "question": "What is dropout in neural networks?",
            "options": [
                "Randomly deactivating neurons during training to prevent overfitting",
                "Removing entire layers from a network",
                "A learning rate schedule",
                "A type of activation function"
            ],
            "answer": 0, "difficulty": "intermediate"
        },
        {
            "id": 5, "question": "What is a transformer architecture?",
            "options": [
                "A power supply for GPUs",
                "A neural network architecture using self-attention, used in models like GPT and BERT",
                "A type of CNN for 3D images",
                "A recurrent neural network variant"
            ],
            "answer": 1, "difficulty": "advanced"
        },
        {
            "id": 6, "question": "What activation function is commonly used in hidden layers of deep networks?",
            "options": ["Sigmoid", "ReLU (Rectified Linear Unit)", "Tanh", "Linear"],
            "answer": 1, "difficulty": "intermediate"
        },
        {
            "id": 7, "question": "What is batch normalization?",
            "options": [
                "Normalizing the batch size",
                "Normalizing layer inputs to stabilize and speed up training",
                "A data preprocessing step",
                "A type of regularization using batches"
            ],
            "answer": 1, "difficulty": "advanced"
        },
        {
            "id": 8, "question": "What is transfer learning?",
            "options": [
                "Moving a model from one server to another",
                "Using a pre-trained model as a starting point for a new task",
                "Converting a model to a different framework",
                "Training a model on multiple GPUs"
            ],
            "answer": 1, "difficulty": "intermediate"
        },
    ],
}

# For skills not in ASSESSMENT_QUESTIONS, provide a generic fallback
GENERIC_QUESTIONS = [
    {
        "id": 1, "question": "How would you rate your familiarity with this technology?",
        "options": ["Just heard of it", "Read about it", "Used it in small projects", "Used professionally"],
        "answer": 3, "difficulty": "beginner"
    },
    {
        "id": 2, "question": "Have you completed any official certifications or courses for this skill?",
        "options": ["No", "Partially completed a course", "Completed at least one course", "Multiple certifications"],
        "answer": 2, "difficulty": "beginner"
    },
    {
        "id": 3, "question": "Can you explain core concepts of this technology to someone else?",
        "options": ["Not really", "Basic overview only", "Yes, clearly", "Yes, in-depth with examples"],
        "answer": 3, "difficulty": "intermediate"
    },
    {
        "id": 4, "question": "Have you built any projects using this technology?",
        "options": ["No projects", "Started but incomplete", "1-2 small projects", "Multiple production projects"],
        "answer": 2, "difficulty": "intermediate"
    },
    {
        "id": 5, "question": "How comfortable are you debugging issues in this technology?",
        "options": ["I can't debug yet", "Need a lot of help", "Can debug common issues", "Can debug complex issues"],
        "answer": 2, "difficulty": "intermediate"
    },
    {
        "id": 6, "question": "Do you understand best practices and design patterns for this skill?",
        "options": ["No", "Aware of some basics", "Know common patterns", "Expert-level knowledge"],
        "answer": 2, "difficulty": "advanced"
    },
    {
        "id": 7, "question": "Have you collaborated with others using this technology?",
        "options": ["Solo only", "Minor collaboration", "Team projects", "Led a team using this"],
        "answer": 2, "difficulty": "advanced"
    },
    {
        "id": 8, "question": "Can you integrate this skill with other technologies effectively?",
        "options": ["Not yet", "Basic integration", "Yes, commonly", "Yes, complex integrations"],
        "answer": 3, "difficulty": "advanced"
    },
]

LEARNING_RESOURCES = {
    "Python": [
        {"title": "Python Official Documentation", "url": "https://docs.python.org/3/", "type": "docs", "free": True},
        {"title": "CS50P - Python (Harvard)", "url": "https://cs50.harvard.edu/python/", "type": "course", "free": True},
        {"title": "Automate the Boring Stuff with Python", "url": "https://automatetheboringstuff.com/", "type": "book", "free": True},
        {"title": "Real Python Tutorials", "url": "https://realpython.com/", "type": "tutorial", "free": True},
        {"title": "Python on LeetCode", "url": "https://leetcode.com/", "type": "practice", "free": True},
    ],
    "JavaScript": [
        {"title": "MDN Web Docs - JavaScript", "url": "https://developer.mozilla.org/en-US/docs/Web/JavaScript", "type": "docs", "free": True},
        {"title": "javascript.info", "url": "https://javascript.info/", "type": "tutorial", "free": True},
        {"title": "freeCodeCamp JS Algorithms", "url": "https://www.freecodecamp.org/", "type": "course", "free": True},
        {"title": "Eloquent JavaScript", "url": "https://eloquentjavascript.net/", "type": "book", "free": True},
    ],
    "Machine Learning": [
        {"title": "Coursera ML Specialization (Andrew Ng)", "url": "https://www.coursera.org/specializations/machine-learning-introduction", "type": "course", "free": False},
        {"title": "fast.ai - Practical Deep Learning", "url": "https://www.fast.ai/", "type": "course", "free": True},
        {"title": "Scikit-learn Documentation", "url": "https://scikit-learn.org/stable/documentation.html", "type": "docs", "free": True},
        {"title": "Kaggle ML Courses", "url": "https://www.kaggle.com/learn", "type": "course", "free": True},
    ],
    "React.js": [
        {"title": "React Official Documentation", "url": "https://react.dev/", "type": "docs", "free": True},
        {"title": "freeCodeCamp React", "url": "https://www.freecodecamp.org/", "type": "course", "free": True},
        {"title": "React - The Complete Guide (Udemy)", "url": "https://www.udemy.com/course/react-the-complete-guide-incl-redux/", "type": "course", "free": False},
        {"title": "Scrimba React Course", "url": "https://scrimba.com/", "type": "course", "free": True},
    ],
    "SQL": [
        {"title": "SQLZoo", "url": "https://sqlzoo.net/", "type": "practice", "free": True},
        {"title": "Mode SQL Tutorial", "url": "https://mode.com/sql-tutorial/", "type": "tutorial", "free": True},
        {"title": "PostgreSQL Documentation", "url": "https://www.postgresql.org/docs/", "type": "docs", "free": True},
        {"title": "LeetCode SQL Problems", "url": "https://leetcode.com/problemset/database/", "type": "practice", "free": True},
    ],
    "Deep Learning": [
        {"title": "Deep Learning Specialization (Coursera)", "url": "https://www.coursera.org/specializations/deep-learning", "type": "course", "free": False},
        {"title": "fast.ai Deep Learning", "url": "https://course.fast.ai/", "type": "course", "free": True},
        {"title": "PyTorch Tutorials", "url": "https://pytorch.org/tutorials/", "type": "docs", "free": True},
        {"title": "TensorFlow Tutorials", "url": "https://www.tensorflow.org/tutorials", "type": "docs", "free": True},
    ],
    "Data Science": [
        {"title": "Kaggle Data Science Courses", "url": "https://www.kaggle.com/learn", "type": "course", "free": True},
        {"title": "DataCamp", "url": "https://www.datacamp.com/", "type": "course", "free": False},
        {"title": "Pandas Documentation", "url": "https://pandas.pydata.org/docs/", "type": "docs", "free": True},
        {"title": "Towards Data Science (Medium)", "url": "https://towardsdatascience.com/", "type": "blog", "free": True},
    ],
    "Git": [
        {"title": "Pro Git Book", "url": "https://git-scm.com/book/en/v2", "type": "book", "free": True},
        {"title": "GitHub Learning Lab", "url": "https://github.com/skills", "type": "course", "free": True},
        {"title": "Learn Git Branching", "url": "https://learngitbranching.js.org/", "type": "interactive", "free": True},
    ],
    "Docker": [
        {"title": "Docker Official Documentation", "url": "https://docs.docker.com/", "type": "docs", "free": True},
        {"title": "Play with Docker", "url": "https://labs.play-with-docker.com/", "type": "practice", "free": True},
        {"title": "Docker Mastery (Udemy)", "url": "https://www.udemy.com/course/docker-mastery/", "type": "course", "free": False},
    ],
    "HTML/CSS": [
        {"title": "MDN Web Docs - HTML/CSS", "url": "https://developer.mozilla.org/en-US/docs/Learn", "type": "docs", "free": True},
        {"title": "freeCodeCamp Responsive Web Design", "url": "https://www.freecodecamp.org/", "type": "course", "free": True},
        {"title": "CSS-Tricks", "url": "https://css-tricks.com/", "type": "blog", "free": True},
    ],
    "Node.js": [
        {"title": "Node.js Official Documentation", "url": "https://nodejs.org/en/docs", "type": "docs", "free": True},
        {"title": "The Odin Project - Node.js", "url": "https://www.theodinproject.com/", "type": "course", "free": True},
        {"title": "Node.js Design Patterns Book", "url": "https://www.nodejsdesignpatterns.com/", "type": "book", "free": False},
    ],
    "Cloud Platforms": [
        {"title": "AWS Free Tier", "url": "https://aws.amazon.com/free/", "type": "practice", "free": True},
        {"title": "Google Cloud Skills Boost", "url": "https://cloudskillsboost.google/", "type": "course", "free": True},
        {"title": "Azure Learn", "url": "https://learn.microsoft.com/en-us/azure/", "type": "docs", "free": True},
        {"title": "A Cloud Guru", "url": "https://acloudguru.com/", "type": "course", "free": False},
    ],
}

PROJECT_RECOMMENDATIONS = {
    "AI/ML Engineer": [
        {
            "title": "Movie Recommendation System",
            "description": "Build a collaborative filtering recommendation system using user ratings data.",
            "technologies": ["Python", "NumPy/Pandas", "scikit-learn", "Flask"],
            "difficulty": "Beginner",
            "skills_developed": ["Machine Learning", "Data Science", "Python", "REST APIs"],
            "outcome": "A web app that recommends movies based on user preferences.",
            "duration": "2-3 weeks",
        },
        {
            "title": "Image Classifier with CNN",
            "description": "Train a convolutional neural network to classify images using CIFAR-10 dataset.",
            "technologies": ["Python", "TensorFlow/PyTorch", "NumPy", "Matplotlib"],
            "difficulty": "Intermediate",
            "skills_developed": ["Deep Learning", "Computer Vision", "TensorFlow/PyTorch"],
            "outcome": "A trained CNN model with 85%+ accuracy on image classification.",
            "duration": "3-4 weeks",
        },
        {
            "title": "Sentiment Analysis NLP App",
            "description": "Build an NLP model to analyze sentiment of product reviews or tweets.",
            "technologies": ["Python", "Transformers (HuggingFace)", "FastAPI", "React"],
            "difficulty": "Intermediate",
            "skills_developed": ["NLP", "Deep Learning", "Python", "REST APIs"],
            "outcome": "A full-stack sentiment analysis application with real-time predictions.",
            "duration": "3-4 weeks",
        },
        {
            "title": "Stock Price Prediction",
            "description": "Use LSTM networks to predict stock prices based on historical data.",
            "technologies": ["Python", "TensorFlow", "Pandas", "Plotly"],
            "difficulty": "Advanced",
            "skills_developed": ["Deep Learning", "Data Science", "Time Series Analysis"],
            "outcome": "An LSTM model with visualization dashboard for price prediction.",
            "duration": "4-6 weeks",
        },
    ],
    "Full Stack Developer": [
        {
            "title": "Personal Portfolio Website",
            "description": "Build a responsive portfolio website showcasing your projects and skills.",
            "technologies": ["React.js", "Tailwind CSS", "Node.js", "GitHub Pages"],
            "difficulty": "Beginner",
            "skills_developed": ["React.js", "HTML/CSS", "JavaScript", "Git"],
            "outcome": "A live portfolio website accessible to recruiters.",
            "duration": "1-2 weeks",
        },
        {
            "title": "Real-Time Chat Application",
            "description": "Build a chat app with rooms, authentication, and real-time messaging.",
            "technologies": ["React.js", "Node.js", "Socket.io", "MongoDB"],
            "difficulty": "Intermediate",
            "skills_developed": ["React.js", "Node.js", "REST APIs", "MongoDB"],
            "outcome": "A fully functional chat app deployed on Heroku/Railway.",
            "duration": "3-4 weeks",
        },
        {
            "title": "E-Commerce Platform",
            "description": "Build a full-stack e-commerce platform with cart, auth, and payment.",
            "technologies": ["React.js", "Node.js", "PostgreSQL", "Stripe API"],
            "difficulty": "Advanced",
            "skills_developed": ["React.js", "Node.js", "SQL", "REST APIs", "Docker"],
            "outcome": "A production-ready e-commerce store with payment integration.",
            "duration": "6-8 weeks",
        },
    ],
    "Data Analyst": [
        {
            "title": "COVID-19 Data Dashboard",
            "description": "Analyze and visualize COVID-19 data with interactive charts.",
            "technologies": ["Python", "Pandas", "Plotly Dash", "SQL"],
            "difficulty": "Beginner",
            "skills_developed": ["Data Science", "SQL", "Data Visualization", "Python"],
            "outcome": "An interactive dashboard showing COVID trends globally.",
            "duration": "2 weeks",
        },
        {
            "title": "Sales Analytics Report",
            "description": "Analyze sales data to find trends, top products, and customer insights.",
            "technologies": ["Python", "Pandas", "Power BI/Tableau", "SQL"],
            "difficulty": "Intermediate",
            "skills_developed": ["SQL", "Data Visualization", "NumPy/Pandas", "Data Science"],
            "outcome": "A comprehensive sales analytics report with actionable insights.",
            "duration": "2-3 weeks",
        },
        {
            "title": "Customer Churn Prediction",
            "description": "Build a predictive model to identify customers likely to churn.",
            "technologies": ["Python", "scikit-learn", "Pandas", "Matplotlib"],
            "difficulty": "Advanced",
            "skills_developed": ["Machine Learning", "Data Science", "SQL", "Python"],
            "outcome": "A churn prediction model with business recommendations.",
            "duration": "4 weeks",
        },
    ],
    "Python Developer": [
        {
            "title": "Task Management REST API",
            "description": "Build a full CRUD REST API for task management with authentication.",
            "technologies": ["Python", "FastAPI", "SQLite", "JWT Auth"],
            "difficulty": "Beginner",
            "skills_developed": ["Python", "Django/Flask/FastAPI", "REST APIs", "SQL"],
            "outcome": "A documented REST API ready for frontend integration.",
            "duration": "2 weeks",
        },
        {
            "title": "Web Scraper & Data Pipeline",
            "description": "Build a scraper that collects, cleans, and stores data automatically.",
            "technologies": ["Python", "BeautifulSoup", "Scrapy", "PostgreSQL"],
            "difficulty": "Intermediate",
            "skills_developed": ["Python", "SQL", "Data Science", "NumPy/Pandas"],
            "outcome": "An automated data pipeline collecting structured data daily.",
            "duration": "3 weeks",
        },
        {
            "title": "Microservices with FastAPI",
            "description": "Build a microservices architecture with API gateway and service discovery.",
            "technologies": ["Python", "FastAPI", "Docker", "Redis", "PostgreSQL"],
            "difficulty": "Advanced",
            "skills_developed": ["Python", "Docker", "REST APIs", "Cloud Platforms"],
            "outcome": "A production-ready microservices system with Docker Compose.",
            "duration": "5-6 weeks",
        },
    ],
    "Cybersecurity Analyst": [
        {
            "title": "Network Port Scanner",
            "description": "Build a Python-based network scanner to identify open ports and services.",
            "technologies": ["Python", "Scapy", "Socket", "Linux"],
            "difficulty": "Beginner",
            "skills_developed": ["Python", "Networking", "Security Fundamentals", "Linux/Unix"],
            "outcome": "A CLI tool for network reconnaissance and security auditing.",
            "duration": "2 weeks",
        },
        {
            "title": "Password Strength Analyzer",
            "description": "Build a tool that analyzes password strength and detects common vulnerabilities.",
            "technologies": ["Python", "React.js", "REST APIs"],
            "difficulty": "Beginner",
            "skills_developed": ["Python", "Security Fundamentals", "Cryptography"],
            "outcome": "A web tool that rates password security and suggests improvements.",
            "duration": "1-2 weeks",
        },
        {
            "title": "Log Analysis & Threat Detection System",
            "description": "Build a SIEM-like system that parses logs and detects suspicious patterns.",
            "technologies": ["Python", "ELK Stack", "Machine Learning", "Linux"],
            "difficulty": "Advanced",
            "skills_developed": ["SIEM Tools", "Incident Response", "Linux/Unix", "Machine Learning"],
            "outcome": "An automated threat detection system with alerting capabilities.",
            "duration": "5-6 weeks",
        },
    ],
    "Cloud Engineer": [
        {
            "title": "Deploy App on AWS Free Tier",
            "description": "Deploy a simple web application using EC2, S3, and RDS on AWS.",
            "technologies": ["AWS", "Docker", "Linux", "Python"],
            "difficulty": "Beginner",
            "skills_developed": ["Cloud Platforms", "Docker", "Linux/Unix", "Networking"],
            "outcome": "A live web application hosted on AWS cloud infrastructure.",
            "duration": "2 weeks",
        },
        {
            "title": "Kubernetes Cluster Setup",
            "description": "Set up a local Kubernetes cluster and deploy a containerized application.",
            "technologies": ["Kubernetes", "Docker", "Helm", "Linux"],
            "difficulty": "Intermediate",
            "skills_developed": ["Kubernetes", "Docker", "Cloud Platforms", "Linux/Unix"],
            "outcome": "A local K8s cluster with automated scaling and deployment.",
            "duration": "3-4 weeks",
        },
        {
            "title": "CI/CD Pipeline with GitHub Actions",
            "description": "Build an automated CI/CD pipeline with testing, building, and deployment.",
            "technologies": ["GitHub Actions", "Docker", "AWS/GCP", "Linux"],
            "difficulty": "Advanced",
            "skills_developed": ["CI/CD", "Docker", "Cloud Platforms", "Infrastructure as Code"],
            "outcome": "A fully automated deployment pipeline for a web application.",
            "duration": "3-4 weeks",
        },
    ],
}
