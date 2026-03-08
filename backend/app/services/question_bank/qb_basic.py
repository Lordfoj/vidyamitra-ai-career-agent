SKILL_QUESTION_BANK_BASIC = {
    "Python": [
        {
            "q": "Which of the following data types in Python is immutable?",
            "options": ["List", "Dictionary", "Set", "Tuple"],
            "a": "Tuple"
        },
        {
            "q": "What is the primary purpose of the `__init__` method in a Python class?",
            "options": ["To destroy an object", "To initialize a new instance of a class", "To loop through an iterable", "To inherit from a superclass"],
            "a": "To initialize a new instance of a class"
        },
        {
            "q": "Which keyword is used to create an anonymous function in Python?",
            "options": ["def", "func", "lambda", "anon"],
            "a": "lambda"
        },
        {
            "q": "What does a Python decorator do?",
            "options": ["Formats strings", "Modifies the behavior of a function or class", "Creates a user interface", "Generates random numbers"],
            "a": "Modifies the behavior of a function or class"
        },
        {
            "q": "Which of the following is the correct syntax for a list comprehension?",
            "options": ["[x for x in range(5)]", "(x in range(5))", "{x: x for range(5)}", "[for x in range(5)]"],
            "a": "[x for x in range(5)]"
        }
    ],
    "Machine Learning": [
        {
            "q": "What occurs when a model performs exceptionally well on training data but poorly on unseen test data?",
            "options": ["Underfitting", "Overfitting", "Cross-validation", "Bias"],
            "a": "Overfitting"
        },
        {
            "q": "Which of the following is an example of an unsupervised learning algorithm?",
            "options": ["Linear Regression", "Support Vector Machines", "K-Means Clustering", "Random Forest"],
            "a": "K-Means Clustering"
        },
        {
            "q": "What is the purpose of the gradient descent algorithm?",
            "options": ["To normalize the dataset", "To minimize the loss function by updating model weights", "To split data into training and testing sets", "To increase data dimensionality"],
            "a": "To minimize the loss function by updating model weights"
        },
        {
            "q": "Which evaluation metric is generally best for a highly imbalanced classification dataset?",
            "options": ["Accuracy", "Mean Squared Error", "F1-Score", "R-squared"],
            "a": "F1-Score"
        },
        {
            "q": "What is the primary purpose of cross-validation?",
            "options": ["To speed up training time", "To clean missing values from the data", "To convert categorical variables into numerical ones", "To assess how the model will generalize to an independent dataset"],
            "a": "To assess how the model will generalize to an independent dataset"
        }
    ],
    "Deep Learning": [
        {
            "q": "Which activation function is widely used in hidden layers to mitigate the vanishing gradient problem?",
            "options": ["Sigmoid", "Tanh", "ReLU", "Softmax"],
            "a": "ReLU"
        },
        {
            "q": "What is a hyperparameter in the context of deep learning?",
            "options": ["A parameter learned during training", "A configuration value set before the learning process begins", "The final output layer", "The loss function used"],
            "a": "A configuration value set before the learning process begins"
        },
        {
            "q": "Which algorithm computes the gradient of the loss function with respect to the network's weights?",
            "options": ["Forward propagation", "Backpropagation", "K-Nearest Neighbors", "Principal Component Analysis"],
            "a": "Backpropagation"
        },
        {
            "q": "What does one 'epoch' represent during neural network training?",
            "options": ["One forward pass of a single batch", "One complete pass through the entire training dataset", "The initialization of weights", "One layer of the network"],
            "a": "One complete pass through the entire training dataset"
        },
        {
            "q": "What is dropout primarily used for in deep learning?",
            "options": ["Increasing training speed", "Handling missing data", "Preventing overfitting", "Optimizing memory usage"],
            "a": "Preventing overfitting"
        }
    ],
    "TensorFlow": [
        {
            "q": "What is the primary multidimensional data array used in TensorFlow?",
            "options": ["DataFrame", "List", "Tensor", "Series"],
            "a": "Tensor"
        },
        {
            "q": "Which high-level neural networks API is tightly integrated into TensorFlow 2.x?",
            "options": ["PyTorch", "Keras", "Scikit-learn", "Theano"],
            "a": "Keras"
        },
        {
            "q": "What is a computational graph in the context of TensorFlow?",
            "options": ["A series of mathematical operations represented as nodes and edges", "A dashboard for visualizing data", "A database schema", "A network topology diagram"],
            "a": "A series of mathematical operations represented as nodes and edges"
        },
        {
            "q": "Which TensorFlow object records operations for automatic differentiation?",
            "options": ["tf.Variable", "tf.Constant", "tf.GradientTape", "tf.Optimizer"],
            "a": "tf.GradientTape"
        },
        {
            "q": "How do you define a tensor whose value cannot be changed after creation?",
            "options": ["tf.constant()", "tf.tensor()", "tf.immutable()", "tf.static()"],
            "a": "tf.constant()"
        }
    ],
    "PyTorch": [
        {
            "q": "Which company originally developed the PyTorch framework?",
            "options": ["Google", "Microsoft", "Meta (Facebook)", "OpenAI"],
            "a": "Meta (Facebook)"
        },
        {
            "q": "What type of computational graphs does PyTorch use natively?",
            "options": ["Static graphs", "Dynamic computational graphs (Define-by-Run)", "Directed acyclic graphs only", "Non-differentiable graphs"],
            "a": "Dynamic computational graphs (Define-by-Run)"
        },
        {
            "q": "Which core module contains classes and functions for building neural network layers in PyTorch?",
            "options": ["torch.layers", "torch.net", "torch.models", "torch.nn"],
            "a": "torch.nn"
        },
        {
            "q": "How do you transfer a PyTorch tensor to be processed by a GPU?",
            "options": ["tensor.to('cuda')", "tensor.gpu()", "tensor.move('gpu')", "tensor.device()"],
            "a": "tensor.to('cuda')"
        },
        {
            "q": "Which function is called to clear the gradients of all optimized `torch.Tensor`s?",
            "options": ["loss.backward()", "optimizer.zero_grad()", "model.reset()", "optimizer.clear()"],
            "a": "optimizer.zero_grad()"
        }
    ],
    "Neural Networks": [
        {
            "q": "What is the simplest type of artificial neural network called?",
            "options": ["Convolutional Neural Network", "Recurrent Neural Network", "Perceptron", "Transformer"],
            "a": "Perceptron"
        },
        {
            "q": "Which layer of a neural network directly receives the raw data?",
            "options": ["Hidden layer", "Output layer", "Dense layer", "Input layer"],
            "a": "Input layer"
        },
        {
            "q": "What component determines the output of a neuron given its input or set of inputs?",
            "options": ["Learning rate", "Activation function", "Batch size", "Epoch counter"],
            "a": "Activation function"
        },
        {
            "q": "What is the role of 'bias' in a neural network?",
            "options": ["To introduce prejudice into the dataset", "To shift the activation function to better fit the data", "To measure the error rate", "To replace missing weights"],
            "a": "To shift the activation function to better fit the data"
        },
        {
            "q": "Which neural network architecture is explicitly designed for processing grid-like data, such as images?",
            "options": ["Recurrent Neural Network (RNN)", "Multilayer Perceptron (MLP)", "Convolutional Neural Network (CNN)", "Generative Adversarial Network (GAN)"],
            "a": "Convolutional Neural Network (CNN)"
        }
    ],
    "Statistics": [
        {
            "q": "Which measure of central tendency represents the middle value of an ordered dataset?",
            "options": ["Mean", "Median", "Mode", "Variance"],
            "a": "Median"
        },
        {
            "q": "In hypothesis testing, what does a p-value less than the significance level (e.g., 0.05) typically indicate?",
            "options": ["Accept the null hypothesis", "Reject the null hypothesis", "The test is inconclusive", "The data is normally distributed"],
            "a": "Reject the null hypothesis"
        },
        {
            "q": "What does standard deviation measure in a dataset?",
            "options": ["The total sum of all values", "The average value of the dataset", "The amount of variation or dispersion from the mean", "The difference between the maximum and minimum values"],
            "a": "The amount of variation or dispersion from the mean"
        },
        {
            "q": "What is a characteristic of a normal (Gaussian) distribution?",
            "options": ["It is bimodal", "The mean, median, and mode are all equal", "It is heavily skewed to the right", "It only takes discrete integer values"],
            "a": "The mean, median, and mode are all equal"
        },
        {
            "q": "A correlation coefficient of -0.9 indicates what kind of relationship between two variables?",
            "options": ["A strong positive correlation", "A weak negative correlation", "No correlation", "A strong negative correlation"],
            "a": "A strong negative correlation"
        }
    ],
    "Data Analysis": [
        {
            "q": "What is the primary goal of Exploratory Data Analysis (EDA)?",
            "options": ["To deploy a machine learning model to production", "To analyze datasets to summarize their main characteristics, often using visual methods", "To encrypt sensitive data", "To write SQL queries for database creation"],
            "a": "To analyze datasets to summarize their main characteristics, often using visual methods"
        },
        {
            "q": "In data analysis, what is an outlier?",
            "options": ["A missing value in a column", "A data point that differs significantly from other observations", "The most frequent value in a dataset", "A categorical variable"],
            "a": "A data point that differs significantly from other observations"
        },
        {
            "q": "What does feature engineering involve?",
            "options": ["Designing the user interface for a data dashboard", "Creating new input variables from existing data to improve model performance", "Setting up a cloud database", "Deleting all missing values from a dataset"],
            "a": "Creating new input variables from existing data to improve model performance"
        },
        {
            "q": "Which technique is commonly used to handle missing data?",
            "options": ["Imputation (e.g., filling with mean or median)", "Cross-validation", "Gradient descent", "Hashing"],
            "a": "Imputation (e.g., filling with mean or median)"
        },
        {
            "q": "What is a categorical variable?",
            "options": ["A variable that can take on an infinite number of values", "A variable that represents a category or group, taking on a limited number of possible values", "A variable representing continuous time", "A variable containing only numbers"],
            "a": "A variable that represents a category or group, taking on a limited number of possible values"
        }
    ],
    "Pandas": [
        {
            "q": "Which Pandas data structure is a 2-dimensional labeled data structure with columns of potentially different types?",
            "options": ["Series", "DataFrame", "Panel", "Array"],
            "a": "DataFrame"
        },
        {
            "q": "Which method is used to read a CSV file into a Pandas DataFrame?",
            "options": ["pd.read_csv()", "pd.open_csv()", "pd.load()", "pd.import_csv()"],
            "a": "pd.read_csv()"
        },
        {
            "q": "What is the difference between `.loc` and `.iloc` in Pandas?",
            "options": [".loc is for integer-location based indexing, .iloc is for label-based indexing", ".loc is for label-based indexing, .iloc is for integer-location based indexing", "There is no difference", ".loc is used for rows, .iloc is used for columns"],
            "a": ".loc is for label-based indexing, .iloc is for integer-location based indexing"
        },
        {
            "q": "Which method is used to fill NaN (missing) values in a DataFrame?",
            "options": ["df.dropna()", "df.replace()", "df.fillna()", "df.insert()"],
            "a": "df.fillna()"
        },
        {
            "q": "Which Pandas function is used to split data into groups based on some criteria?",
            "options": ["df.split()", "df.groupby()", "df.cluster()", "df.divide()"],
            "a": "df.groupby()"
        }
    ],
    "NumPy": [
        {
            "q": "What is the core data structure in the NumPy library?",
            "options": ["List", "Dictionary", "ndarray", "DataFrame"],
            "a": "ndarray"
        },
        {
            "q": "Which attribute returns the dimensions (number of rows and columns) of a NumPy array?",
            "options": ["array.size", "array.shape", "array.ndim", "array.length"],
            "a": "array.shape"
        },
        {
            "q": "How does NumPy handle arithmetic operations between arrays of different shapes?",
            "options": ["It raises an error immediately", "Through a mechanism called Broadcasting", "It automatically truncates the larger array", "It pads the smaller array with zeros"],
            "a": "Through a mechanism called Broadcasting"
        },
        {
            "q": "Which function generates an array of evenly spaced numbers over a specified interval?",
            "options": ["np.arange()", "np.zeros()", "np.empty()", "np.linspace()"],
            "a": "np.linspace()"
        },
        {
            "q": "How do you calculate the dot product of two NumPy arrays, `a` and `b`?",
            "options": ["a * b", "np.dot(a, b)", "a.cross(b)", "np.multiply(a, b)"],
            "a": "np.dot(a, b)"
        }
    ],
    "Java": [
        {
            "q": "What component is responsible for converting Java bytecode into machine-specific code?",
            "options": ["Java Compiler (javac)", "Java Virtual Machine (JVM)", "Java Runtime Environment (JRE)", "Java Development Kit (JDK)"],
            "a": "Java Virtual Machine (JVM)"
        },
        {
            "q": "Which keyword is used to signify that a variable or method belongs to the class, rather than an instance of the class?",
            "options": ["public", "final", "static", "abstract"],
            "a": "static"
        },
        {
            "q": "Which Object-Oriented concept refers to hiding the internal state and requiring all interaction to be performed through an object's methods?",
            "options": ["Inheritance", "Polymorphism", "Encapsulation", "Abstraction"],
            "a": "Encapsulation"
        },
        {
            "q": "What is the primary difference between an Interface and an Abstract Class in Java 8+?",
            "options": ["Abstract classes cannot have methods with a body", "A class can implement multiple interfaces but can only inherit from one abstract class", "Interfaces can have constructors", "Variables in an abstract class are implicitly final"],
            "a": "A class can implement multiple interfaces but can only inherit from one abstract class"
        },
        {
            "q": "Which block of a try-catch-finally statement always executes, regardless of whether an exception is thrown?",
            "options": ["try", "catch", "finally", "throws"],
            "a": "finally"
        }
    ],
    "SQL": [
        {
            "q": "Which SQL statement is used to extract data from a database?",
            "options": ["GET", "OPEN", "EXTRACT", "SELECT"],
            "a": "SELECT"
        },
        {
            "q": "What type of JOIN returns only the rows that have matching values in both tables?",
            "options": ["INNER JOIN", "LEFT JOIN", "RIGHT JOIN", "FULL OUTER JOIN"],
            "a": "INNER JOIN"
        },
        {
            "q": "Which clause is used to filter the results of a GROUP BY operation?",
            "options": ["WHERE", "ORDER BY", "HAVING", "LIMIT"],
            "a": "HAVING"
        },
        {
            "q": "What is a Foreign Key?",
            "options": ["A key used to encrypt the database", "A primary key from another table used to establish a relationship", "A column that cannot contain NULL values", "An index created to speed up queries"],
            "a": "A primary key from another table used to establish a relationship"
        },
        {
            "q": "What does the 'C' in the ACID properties of database transactions stand for?",
            "options": ["Concurrency", "Consistency", "Capability", "Cascading"],
            "a": "Consistency"
        }
    ],
    "REST APIs": [
        {
            "q": "Which HTTP method is conventionally used to retrieve data from a server?",
            "options": ["POST", "PUT", "GET", "DELETE"],
            "a": "GET"
        },
        {
            "q": "What does an HTTP status code of 201 indicate?",
            "options": ["OK", "Created", "No Content", "Bad Request"],
            "a": "Created"
        },
        {
            "q": "What is the most common data format used for sending and receiving data in modern REST APIs?",
            "options": ["XML", "JSON", "HTML", "YAML"],
            "a": "JSON"
        },
        {
            "q": "Which REST constraint dictates that every request from client to server must contain all the information needed to understand the request?",
            "options": ["Client-Server", "Cacheable", "Layered System", "Statelessness"],
            "a": "Statelessness"
        },
        {
            "q": "What is an API endpoint?",
            "options": ["The server hardware hosting the API", "A specific URL where an API can be accessed by a client application", "The final line of code in an API function", "The database where API data is stored"],
            "a": "A specific URL where an API can be accessed by a client application"
        }
    ],
    "Docker": [
        {
            "q": "What is the main difference between a Docker container and a traditional Virtual Machine?",
            "options": ["Containers require a hypervisor", "Virtual Machines share the host operating system kernel", "Containers share the host operating system kernel", "Containers can only run on Linux"],
            "a": "Containers share the host operating system kernel"
        },
        {
            "q": "Which file contains the instructional steps to build a Docker image?",
            "options": ["docker-compose.yml", "Dockerfile", "image.json", "build.sh"],
            "a": "Dockerfile"
        },
        {
            "q": "What command is used to list all currently running Docker containers?",
            "options": ["docker images", "docker run", "docker ps", "docker ls"],
            "a": "docker ps"
        },
        {
            "q": "What is the preferred mechanism for persisting data generated by a Docker container?",
            "options": ["Docker Volumes", "Bind mounts", "tmpfs mounts", "Writing to the container's writable layer"],
            "a": "Docker Volumes"
        },
        {
            "q": "What is the primary purpose of Docker Compose?",
            "options": ["To compress Docker images", "To define and run multi-container Docker applications", "To push images to Docker Hub", "To monitor container CPU usage"],
            "a": "To define and run multi-container Docker applications"
        }
    ],
    "Databases": [
        {
            "q": "Which type of database stores data in tables with predefined schemas and relationships?",
            "options": ["Document Database", "Key-Value Store", "Relational Database (RDBMS)", "Graph Database"],
            "a": "Relational Database (RDBMS)"
        },
        {
            "q": "What is database normalization?",
            "options": ["Increasing database redundancy for backup purposes", "Organizing data to minimize redundancy and dependency", "Encrypting database passwords", "Converting SQL to NoSQL"],
            "a": "Organizing data to minimize redundancy and dependency"
        },
        {
            "q": "What is a common use case for a NoSQL Document database like MongoDB?",
            "options": ["Strict tabular data with complex joins", "Storing unstructured or semi-structured JSON-like data", "High-frequency stock trading systems", "Replacing the CPU cache"],
            "a": "Storing unstructured or semi-structured JSON-like data"
        },
        {
            "q": "What database structure is used to improve the speed of data retrieval operations on a table?",
            "options": ["View", "Index", "Trigger", "Stored Procedure"],
            "a": "Index"
        },
        {
            "q": "Which CAP theorem property ensures that every read receives the most recent write or an error?",
            "options": ["Consistency", "Availability", "Partition Tolerance", "Concurrency"],
            "a": "Consistency"
        }
    ],
    "HTML": [
        {
            "q": "What does HTML stand for?",
            "options": ["Hyperlinks and Text Markup Language", "Hyper Text Markup Language", "Home Tool Markup Language", "Hyper Tool Multi Language"],
            "a": "Hyper Text Markup Language"
        },
        {
            "q": "Which HTML element is used to define the largest heading?",
            "options": ["<heading>", "<h6>", "<h1>", "<head>"],
            "a": "<h1>"
        },
        {
            "q": "What is the correct HTML element for inserting an image?",
            "options": ["<image src='image.gif' alt='MyImage'>", "<img href='image.gif' alt='MyImage'>", "<img src='image.gif' alt='MyImage'>", "<pic src='image.gif'>"],
            "a": "<img src='image.gif' alt='MyImage'>"
        },
        {
            "q": "Which attribute specifies an alternate text for an image, if the image cannot be displayed?",
            "options": ["title", "src", "alt", "longdesc"],
            "a": "alt"
        },
        {
            "q": "What is the purpose of the `<!DOCTYPE html>` declaration?",
            "options": ["To link an external CSS file", "To instruct the web browser about what version of HTML the page is written in", "To create a comment in HTML", "To define the document's body"],
            "a": "To instruct the web browser about what version of HTML the page is written in"
        }
    ],
    "CSS": [
        {
            "q": "What does CSS stand for?",
            "options": ["Computer Style Sheets", "Cascading Style Sheets", "Creative Style Sheets", "Colorful Style Sheets"],
            "a": "Cascading Style Sheets"
        },
        {
            "q": "Which HTML attribute is used to define inline styles?",
            "options": ["class", "style", "font", "styles"],
            "a": "style"
        },
        {
            "q": "How do you select an element with the id 'header' in CSS?",
            "options": [".header", "#header", "header", "*header"],
            "a": "#header"
        },
        {
            "q": "Which property is used to change the background color of an element?",
            "options": ["color", "bgcolor", "background-color", "bg-color"],
            "a": "background-color"
        },
        {
            "q": "What is the CSS Box Model primarily composed of?",
            "options": ["Margins, Borders, Padding, and the Content", "Rows, Columns, Grids, and Flexbox", "Text, Images, Videos, and Links", "Header, Body, Footer, and Aside"],
            "a": "Margins, Borders, Padding, and the Content"
        }
    ],
    "JavaScript": [
        {
            "q": "Which keyword is used to declare a block-scoped variable in modern JavaScript?",
            "options": ["var", "let", "function", "int"],
            "a": "let"
        },
        {
            "q": "What does the `===` operator do in JavaScript?",
            "options": ["Assigns a value", "Compares value only (loose equality)", "Compares both value and type (strict equality)", "Checks if a variable is defined"],
            "a": "Compares both value and type (strict equality)"
        },
        {
            "q": "What is a closure in JavaScript?",
            "options": ["A way to close the browser window", "A function bundled together with references to its lexical environment", "A loop that has finished executing", "An object that has been garbage collected"],
            "a": "A function bundled together with references to its lexical environment"
        },
        {
            "q": "Which method adds one or more elements to the end of an array and returns the new length?",
            "options": ["pop()", "push()", "shift()", "unshift()"],
            "a": "push()"
        },
        {
            "q": "What JavaScript object represents the eventual completion (or failure) of an asynchronous operation?",
            "options": ["Callback", "Async", "Promise", "Timeout"],
            "a": "Promise"
        }
    ],
    "React": [
        {
            "q": "What is React primarily used for?",
            "options": ["Managing databases", "Building user interfaces", "Routing network traffic", "Server-side rendering only"],
            "a": "Building user interfaces"
        },
        {
            "q": "What is JSX?",
            "options": ["A new language created by Google", "A syntax extension for JavaScript that looks similar to HTML", "A CSS framework", "A state management library"],
            "a": "A syntax extension for JavaScript that looks similar to HTML"
        },
        {
            "q": "Which Hook is used to add state to a functional component?",
            "options": ["useEffect", "useContext", "useState", "useReducer"],
            "a": "useState"
        },
        {
            "q": "How is data typically passed from a parent component to a child component in React?",
            "options": ["Through State", "Through Props", "Using Redux", "Through Context API only"],
            "a": "Through Props"
        },
        {
            "q": "What is the Virtual DOM in React?",
            "options": ["A lightweight JavaScript representation of the actual DOM", "A separate browser window", "A cloud-based database", "An obsolete concept replaced by Shadow DOM"],
            "a": "A lightweight JavaScript representation of the actual DOM"
        }
    ],
    "UI Design": [
        {
            "q": "What does UX stand for?",
            "options": ["User Extension", "User Experience", "Universal Exchange", "User Example"],
            "a": "User Experience"
        },
        {
            "q": "What is a wireframe?",
            "options": ["A high-fidelity interactive prototype", "A low-fidelity structural blueprint of a web page", "The final CSS code", "A database schema"],
            "a": "A low-fidelity structural blueprint of a web page"
        },
        {
            "q": "In UI design, what is 'whitespace' (or negative space)?",
            "options": ["The background color must be white", "The empty space between and around elements of a design", "Errors in the HTML code", "Text written in a white font"],
            "a": "The empty space between and around elements of a design"
        },
        {
            "q": "What does web accessibility (a11y) primarily aim to achieve?",
            "options": ["Making websites load faster", "Ensuring websites are usable by people with various disabilities", "Improving SEO rankings", "Translating websites into multiple languages"],
            "a": "Ensuring websites are usable by people with various disabilities"
        },
        {
            "q": "What is the concept of a 'Call to Action' (CTA)?",
            "options": ["An error message", "A prompt on a website that tells the user to take some specified action", "A function in JavaScript", "A method for encrypting user passwords"],
            "a": "A prompt on a website that tells the user to take some specified action"
        }
    ],
    "Linux": [
        {
            "q": "Which Linux command is used to list the files and directories in the current directory?",
            "options": ["cd", "pwd", "ls", "mkdir"],
            "a": "ls"
        },
        {
            "q": "What command is used to change file or directory permissions?",
            "options": ["chown", "chmod", "chgrp", "passwd"],
            "a": "chmod"
        },
        {
            "q": "Which command is used to search for a specific pattern of text within a file?",
            "options": ["find", "grep", "locate", "search"],
            "a": "grep"
        },
        {
            "q": "What does the `sudo` command do?",
            "options": ["Shuts down the computer", "Switches users", "Executes a command with superuser (root) privileges", "Updates the system packages"],
            "a": "Executes a command with superuser (root) privileges"
        },
        {
            "q": "Which command prints the absolute path of the current working directory?",
            "options": ["dir", "pwd", "path", "cwd"],
            "a": "pwd"
        }
    ],
    "Kubernetes": [
        {
            "q": "What is the smallest deployable computing unit that you can create and manage in Kubernetes?",
            "options": ["Node", "Cluster", "Container", "Pod"],
            "a": "Pod"
        },
        {
            "q": "What is the primary function of a Kubernetes Deployment?",
            "options": ["To route external traffic to a cluster", "To provide declarative updates to Pods and ReplicaSets", "To store persistent data", "To monitor cluster logs"],
            "a": "To provide declarative updates to Pods and ReplicaSets"
        },
        {
            "q": "Which component acts as the primary command-line tool for communicating with the Kubernetes control plane?",
            "options": ["kubelet", "kube-proxy", "kubectl", "minikube"],
            "a": "kubectl"
        },
        {
            "q": "What Kubernetes abstraction provides a stable IP address and DNS name to expose a set of Pods?",
            "options": ["Volume", "Namespace", "Service", "ConfigMap"],
            "a": "Service"
        },
        {
            "q": "What role does the 'kubelet' play in a Kubernetes cluster?",
            "options": ["It schedules Pods onto Nodes", "It is the agent that runs on each node to ensure containers are running in a Pod", "It stores cluster state data", "It provides load balancing"],
            "a": "It is the agent that runs on each node to ensure containers are running in a Pod"
        }
    ],
    "CI/CD": [
        {
            "q": "What does CI stand for in CI/CD?",
            "options": ["Continuous Implementation", "Continuous Integration", "Code Inspection", "Cloud Integration"],
            "a": "Continuous Integration"
        },
        {
            "q": "What is the main goal of Continuous Integration?",
            "options": ["To automatically deploy code to production", "To merge developers' working copies to a shared mainline frequently", "To write code automatically using AI", "To eliminate the need for testing"],
            "a": "To merge developers' working copies to a shared mainline frequently"
        },
        {
            "q": "What is the difference between Continuous Delivery and Continuous Deployment?",
            "options": ["Delivery is manual, Deployment is automatic to production", "Deployment is manual, Delivery is automatic to production", "They are exactly the same thing", "Delivery applies to backend, Deployment applies to frontend"],
            "a": "Delivery is manual, Deployment is automatic to production"
        },
        {
            "q": "Which of the following is a popular CI/CD tool?",
            "options": ["Photoshop", "Jenkins", "PostgreSQL", "Nginx"],
            "a": "Jenkins"
        },
        {
            "q": "In a CI/CD pipeline, what is a 'build artifact'?",
            "options": ["A bug introduced by a new commit", "The compiled or packaged output generated by the build process", "The server hosting the pipeline", "The source code repository"],
            "a": "The compiled or packaged output generated by the build process"
        }
    ],
    "Cloud Computing": [
        {
            "q": "Which cloud service model provides a complete, managed application to the end user?",
            "options": ["IaaS (Infrastructure as a Service)", "PaaS (Platform as a Service)", "SaaS (Software as a Service)", "FaaS (Function as a Service)"],
            "a": "SaaS (Software as a Service)"
        },
        {
            "q": "What is cloud elasticity?",
            "options": ["The ability to encrypt data at rest", "The ability to automatically scale resources up or down based on demand", "The ability to run multiple operating systems", "The physical distance between data centers"],
            "a": "The ability to automatically scale resources up or down based on demand"
        },
        {
            "q": "Which type of cloud deployment is shared by multiple organizations over the public internet?",
            "options": ["Private Cloud", "Public Cloud", "Hybrid Cloud", "On-Premises"],
            "a": "Public Cloud"
        },
        {
            "q": "What does 'High Availability' (HA) mean in cloud computing?",
            "options": ["Systems are designed to operate continuously without failure for a long time", "Systems have the highest amount of RAM available", "Systems are always connected to the internet via satellite", "Systems are free to use"],
            "a": "Systems are designed to operate continuously without failure for a long time"
        },
        {
            "q": "What is a 'Region' in cloud provider terminology?",
            "options": ["A single physical server", "A specific geographical location containing multiple data centers (Availability Zones)", "A virtual machine instance", "A billing account"],
            "a": "A specific geographical location containing multiple data centers (Availability Zones)"
        }
    ],
    "AWS": [
        {
            "q": "Which AWS service provides resizable compute capacity (virtual machines) in the cloud?",
            "options": ["Amazon S3", "Amazon EC2", "AWS Lambda", "Amazon RDS"],
            "a": "Amazon EC2"
        },
        {
            "q": "What is Amazon S3 primarily used for?",
            "options": ["Running relational databases", "Hosting virtual machines", "Object storage for data and files", "Managing DNS records"],
            "a": "Object storage for data and files"
        },
        {
            "q": "Which AWS service enables you to run code without provisioning or managing servers (Serverless)?",
            "options": ["AWS Elastic Beanstalk", "Amazon ECS", "AWS Lambda", "Amazon VPC"],
            "a": "AWS Lambda"
        },
        {
            "q": "What service manages user access and encryption keys across AWS?",
            "options": ["Amazon Route 53", "AWS IAM (Identity and Access Management)", "Amazon CloudFront", "AWS CloudTrail"],
            "a": "AWS IAM (Identity and Access Management)"
        },
        {
            "q": "Which service offers a managed relational database service in AWS?",
            "options": ["Amazon DynamoDB", "Amazon Redshift", "Amazon RDS", "Amazon EFS"],
            "a": "Amazon RDS"
        }
    ],
    "Azure": [
        {
            "q": "Which Microsoft Azure service is equivalent to AWS EC2 (Virtual Machines)?",
            "options": ["Azure Functions", "Azure Virtual Machines", "Azure App Service", "Azure Blob Storage"],
            "a": "Azure Virtual Machines"
        },
        {
            "q": "What is the Azure service used for massive-scale object storage?",
            "options": ["Azure SQL Database", "Azure Cosmos DB", "Azure Blob Storage", "Azure Disk Storage"],
            "a": "Azure Blob Storage"
        },
        {
            "q": "What is Azure Active Directory (Azure AD / Entra ID) used for?",
            "options": ["Hosting web applications", "Identity and access management", "Monitoring network traffic", "Storing relational data"],
            "a": "Identity and access management"
        },
        {
            "q": "In Azure, what is a Resource Group?",
            "options": ["A physical server rack in a data center", "A logical container that holds related resources for an Azure solution", "A type of virtual machine", "A team of Azure administrators"],
            "a": "A logical container that holds related resources for an Azure solution"
        },
        {
            "q": "What is Azure's globally distributed, multi-model NoSQL database service called?",
            "options": ["Azure SQL", "Azure Synapse", "Azure Cosmos DB", "Azure Cache for Redis"],
            "a": "Azure Cosmos DB"
        }
    ],
    "Networking": [
        {
            "q": "Which layer of the OSI model is responsible for logical addressing and routing?",
            "options": ["Data Link Layer", "Network Layer", "Transport Layer", "Application Layer"],
            "a": "Network Layer"
        },
        {
            "q": "What is a primary difference between TCP and UDP?",
            "options": ["TCP is connectionless, UDP is connection-oriented", "TCP guarantees data delivery, UDP does not", "UDP is generally slower than TCP", "TCP is used for broadcasting, UDP for unicast"],
            "a": "TCP guarantees data delivery, UDP does not"
        },
        {
            "q": "What service translates human-readable domain names (like www.example.com) into IP addresses?",
            "options": ["DHCP", "ARP", "DNS", "NAT"],
            "a": "DNS"
        },
        {
            "q": "What is the purpose of a subnet mask?",
            "options": ["To hide your IP address from websites", "To identify which part of an IP address is the network ID and which is the host ID", "To encrypt network traffic", "To assign an IP address dynamically"],
            "a": "To identify which part of an IP address is the network ID and which is the host ID"
        },
        {
            "q": "Which port is traditionally used for secure web browsing (HTTPS)?",
            "options": ["21", "22", "80", "443"],
            "a": "443"
        }
    ],
    "Security": [
        {
            "q": "What does the Principle of Least Privilege dictate?",
            "options": ["Users should share accounts to reduce costs", "Users should be granted only the minimum permissions necessary to perform their job", "All servers must run on the lowest power state", "Data should be encrypted with the smallest key possible"],
            "a": "Users should be granted only the minimum permissions necessary to perform their job"
        },
        {
            "q": "In the CIA triad of information security, what does 'CIA' stand for?",
            "options": ["Confidentiality, Integrity, Availability", "Control, Identity, Authorization", "Cryptography, Inspection, Auditing", "Cyber, Intelligence, Analytics"],
            "a": "Confidentiality, Integrity, Availability"
        },
        {
            "q": "What type of attack involves tricking individuals into revealing sensitive information, often via deceptive emails?",
            "options": ["DDoS Attack", "SQL Injection", "Phishing", "Man-in-the-Middle"],
            "a": "Phishing"
        },
        {
            "q": "What is the purpose of Multi-Factor Authentication (MFA)?",
            "options": ["To allow multiple users to log in simultaneously", "To require two or more verification methods to gain access to a resource", "To encrypt a password multiple times", "To speed up the login process"],
            "a": "To require two or more verification methods to gain access to a resource"
        },
        {
            "q": "Which vulnerability allows an attacker to execute malicious scripts in the web browser of another user?",
            "options": ["SQL Injection", "Cross-Site Scripting (XSS)", "Buffer Overflow", "Insecure Direct Object Reference"],
            "a": "Cross-Site Scripting (XSS)"
        }
    ],
    "Penetration Testing": [
        {
            "q": "What is the term for a penetration tester who is legally authorized to break into a system to find vulnerabilities?",
            "options": ["Black Hat Hacker", "White Hat Hacker", "Script Kiddie", "Insider Threat"],
            "a": "White Hat Hacker"
        },
        {
            "q": "Which tool is commonly used by penetration testers for network discovery and port scanning?",
            "options": ["Nmap", "Wireshark", "Metasploit", "Burp Suite"],
            "a": "Nmap"
        },
        {
            "q": "What is the primary purpose of the Metasploit Framework?",
            "options": ["Creating network diagrams", "Developing, testing, and executing exploit code against a remote target", "Antivirus scanning", "Encrypting hard drives"],
            "a": "Developing, testing, and executing exploit code against a remote target"
        },
        {
            "q": "In penetration testing, what is 'reconnaissance'?",
            "options": ["Exploiting a known vulnerability", "The process of gathering information about the target system before attacking", "Writing the final report for the client", "Removing logs to hide tracks"],
            "a": "The process of gathering information about the target system before attacking"
        },
        {
            "q": "What type of testing is performed when the tester has zero prior knowledge of the target system's internal structure?",
            "options": ["White-box testing", "Gray-box testing", "Black-box testing", "Regression testing"],
            "a": "Black-box testing"
        }
    ],
    "Cryptography": [
        {
            "q": "What is the main difference between symmetric and asymmetric encryption?",
            "options": ["Symmetric uses the same key for encryption and decryption; asymmetric uses a public/private key pair", "Symmetric is only for text; asymmetric is for files", "Symmetric requires internet access; asymmetric does not", "Asymmetric is much faster than symmetric encryption"],
            "a": "Symmetric uses the same key for encryption and decryption; asymmetric uses a public/private key pair"
        },
        {
            "q": "Which of the following is a fundamental property of a cryptographic hash function?",
            "options": ["It is easily reversible", "It generates a fixed-size output from variable-size input", "It uses a public key", "It requires two keys to compute"],
            "a": "It generates a fixed-size output from variable-size input"
        },
        {
            "q": "What is 'salting' in the context of storing passwords?",
            "options": ["Encrypting the database twice", "Adding random data to the password before hashing it", "Compressing the password to save space", "Converting the password to base64"],
            "a": "Adding random data to the password before hashing it"
        },
        {
            "q": "Which algorithm is a widely used example of asymmetric cryptography?",
            "options": ["AES", "DES", "RSA", "SHA-256"],
            "a": "RSA"
        },
        {
            "q": "In a Public Key Infrastructure (PKI), what is used to verify the ownership of a public key?",
            "options": ["A digital certificate", "A password", "A firewall", "A MAC address"],
            "a": "A digital certificate"
        }
    ],
    "Routing": [
        {
            "q": "At which OSI layer do routers primarily operate?",
            "options": ["Layer 1 (Physical)", "Layer 2 (Data Link)", "Layer 3 (Network)", "Layer 4 (Transport)"],
            "a": "Layer 3 (Network)"
        },
        {
            "q": "What is the purpose of a routing table?",
            "options": ["To assign IP addresses to hosts", "To list the MAC addresses of connected devices", "To store paths and determine the best route for forwarding packets", "To block unauthorized network traffic"],
            "a": "To store paths and determine the best route for forwarding packets"
        },
        {
            "q": "Which protocol is the core routing protocol of the Internet, used to exchange routing information between autonomous systems?",
            "options": ["OSPF", "EIGRP", "RIP", "BGP"],
            "a": "BGP"
        },
        {
            "q": "What is a 'Default Gateway'?",
            "options": ["A firewall that blocks all traffic", "The node on a network that serves as an access point to another network", "The main switch in a data center", "The server that assigns DNS records"],
            "a": "The node on a network that serves as an access point to another network"
        },
        {
            "q": "What metric does the OSPF routing protocol use to determine the best path?",
            "options": ["Hop count", "Bandwidth (Cost)", "Delay", "Reliability"],
            "a": "Bandwidth (Cost)"
        }
    ],
    "Switching": [
        {
            "q": "At which OSI layer do standard network switches primarily operate?",
            "options": ["Layer 1 (Physical)", "Layer 2 (Data Link)", "Layer 3 (Network)", "Layer 4 (Transport)"],
            "a": "Layer 2 (Data Link)"
        },
        {
            "q": "What type of address does a Layer 2 switch use to make forwarding decisions?",
            "options": ["IP Address", "Port Number", "MAC Address", "Domain Name"],
            "a": "MAC Address"
        },
        {
            "q": "What is the purpose of a VLAN (Virtual Local Area Network)?",
            "options": ["To connect networks across different continents", "To logically segment a physical network into multiple broadcast domains", "To encrypt traffic on a switch", "To assign dynamic IP addresses"],
            "a": "To logically segment a physical network into multiple broadcast domains"
        },
        {
            "q": "Which protocol prevents routing loops in a Layer 2 network topology?",
            "options": ["ARP", "DHCP", "BGP", "STP (Spanning Tree Protocol)"],
            "a": "STP (Spanning Tree Protocol)"
        },
        {
            "q": "What does a switch do if it receives a frame destined for an unknown MAC address?",
            "options": ["It drops the frame", "It sends the frame back to the sender", "It floods the frame out of all ports except the receiving port", "It queries the DNS server"],
            "a": "It floods the frame out of all ports except the receiving port"
        }
    ],
    "Firewalls": [
        {
            "q": "What is the primary function of a network firewall?",
            "options": ["To speed up internet access", "To monitor and control incoming and outgoing network traffic based on predetermined security rules", "To store backups of network data", "To assign IP addresses to new devices"],
            "a": "To monitor and control incoming and outgoing network traffic based on predetermined security rules"
        },
        {
            "q": "What type of firewall inspects the active connections and knows the state of the traffic across it?",
            "options": ["Packet-filtering firewall", "Stateless firewall", "Stateful inspection firewall", "Hardware firewall only"],
            "a": "Stateful inspection firewall"
        },
        {
            "q": "What does a 'Default Deny' firewall policy mean?",
            "options": ["All traffic is allowed unless explicitly blocked", "All traffic is blocked unless explicitly allowed", "Only internal traffic is blocked", "The firewall is turned off"],
            "a": "All traffic is blocked unless explicitly allowed"
        },
        {
            "q": "What is a DMZ (Demilitarized Zone) in network security?",
            "options": ["A physical room where servers are locked", "A subnetwork that contains and exposes an organization's external-facing services to a larger and untrusted network", "A type of encryption algorithm", "A software patch for firewalls"],
            "a": "A subnetwork that contains and exposes an organization's external-facing services to a larger and untrusted network"
        },
        {
            "q": "Which generation of firewalls combines traditional firewall features with advanced intrusion prevention and deep packet inspection?",
            "options": ["First-generation firewalls", "Proxy firewalls", "Next-Generation Firewalls (NGFW)", "Stateless firewalls"],
            "a": "Next-Generation Firewalls (NGFW)"
        }
    ]
}