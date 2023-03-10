

questions = [{"question":"What is the sybol used to denote a list?", "a":"[]", "b": "{}", "c": "^^", "d": "{%%}", "answer": "a", "explanation": "[] is the symbol that signifies a list" },
             {"question":"What is the sybol used to denote a dictionary?", "a":"[]", "b": "{}", "c": "^^", "d": "{%%}", "answer": "b", "explanation": "{} is the symbol that signifies a dictionary" },
             {"question": "What is the syntax used to create a new Django app?",
"a": "python manage.py createapp myapp",
"b": "python manage.py startapp myapp",
"c": "python manage.py newapp myapp",
"d": "python manage.py appcreate myapp",
"answer": "b",
"explanation": "In Django, new apps are created using the 'startapp' command, like so: 'python manage.py startapp myapp'. This will generate a new directory called 'myapp' with all the necessary files to get started building a new app."
},
{
"question": "What is the symbol used to denote a template variable in Django?",
"a": "{# #}",
"b": "{{ }}",
"c": "{% %}",
"d": "%%",
"answer": "b",
"explanation": "In Django templates, variables are denoted by wrapping them in double curly braces, like so: '{{ my_variable }}'. This allows Django to dynamically substitute values into the template at runtime."
},
{
"question": "What is the syntax used to define a URL pattern in Django?",
"a": "urlpatterns = [path('my_url', views.my_view)]",
"b": "url_patterns = [url('my_url', views.my_view)]",
"c": "urls = [path('my_url', views.my_view)]",
"d": "pattern_urls = [path('my_url', views.my_view)]",
"answer": "a",
"explanation": "In Django, URL patterns are defined using the urlpatterns variable in your app's urls.py file. The correct syntax is therefore 'urlpatterns = [ path('my_url', views.my_view) ]'."
},
{
"question": "What is the purpose of Django's ORM?",
"a": "To allow users to interact with a database using Python code",
"b": "To provide an interface for managing Django apps",
"c": "To generate HTML templates for views",
"d": "To optimize the performance of Django apps",
"answer": "a",
"explanation": "Django's Object-Relational Mapping (ORM) allows users to interact with a database using Python code, rather than writing SQL queries directly. This makes it easier to work with databases in Django and reduces the amount of boilerplate code that needs to be written."
},
{
"question": "What is the syntax used to declare a Django view function?",
"a": "def view(request):",
"b": "function view(request):",
"c": "view def(request):",
"d": "view(request) def:",
"answer": "a",
"explanation": "In Django, view functions are defined using the def keyword followed by the name of the function and a parameter for the HTTP request. The correct syntax is therefore 'def view(request):'."
},
{
"question": "What is the result of the following Python code?\n\nmy_list = [1, 2, 3, 4]\nnew_list = my_list[1:3]\nprint(new_list)",
"a": "[1, 2]",
"b": "[2, 3]",
"c": "[2, 4]",
"d": "[1, 3]",
"answer": "b",
"explanation": "This code slices the list 'my_list' from index 1 up to (but not including) index 3, creating a new list containing the values [2, 3]. This new list is assigned to the variable 'new_list', which is then printed to the console."
},
{
"question": "Which of the following is a valid way to declare a Python class?",
"a": "class MyClass { }",
"b": "def MyClass():",
"c": "class MyClass():",
"d": "class MyClass::",
"answer": "c",
"explanation": "In Python, classes are defined using the 'class' keyword, followed by the name of the class and a colon. The body of the class is indented under the declaration. The correct syntax is therefore 'class MyClass():'."
},
{
"question": "What is the result of the following Python code?\n\nmy_dict = {'a': 1, 'b': 2, 'c': 3}\nprint(my_dict['d'])",
"a": "1",
"b": "2",
"c": "3",
"d": "KeyError",
"answer": "d",
"explanation": "This code tries to access the value associated with the key 'd' in the dictionary 'my_dict'. However, there is no such key in the dictionary, so a KeyError is raised and the program crashes."
},
{
"question": "What is the output of the following Python code?\n\nfor i in range(5):\n if i == 3:\n continue\n print(i)",
"a": "0 1 2 4",
"b": "0 1 2 3 4",
"c": "1 2 3 4",
"d": "0 1 2 3",
"answer": "a",
"explanation": "This code loops through the range 0 to 4 using a 'for' loop. When i == 3, the 'continue' statement is executed, skipping the remaining code in the loop for that iteration. The result is that the numbers 0, 1, 2, and 4 are printed to the console (notice that 3 is skipped). The output is therefore '0 1 2 4'."
},
{
"question": "What is Django?",
"a": "A web server",
"b": "A programming language",
"c": "A web framework",
"d": "A database management system",
"answer": "c",
"explanation": "Django is a web framework for building web applications using the Python programming language."
},
{
"question": "What is the purpose of Django's 'views'?",
"a": "To define the structure of the database",
"b": "To handle HTTP requests and return HTTP responses",
"c": "To create HTML templates",
"d": "To define the URLs for an application",
"answer": "b",
"explanation": "In Django, 'views' are responsible for handling HTTP requests and returning HTTP responses. They define the logic of the application and work with the models and templates to generate dynamic content for the client."
},
{
"question": "What is the purpose of Django's 'models'?",
"a": "To define the structure of the database",
"b": "To handle HTTP requests and return HTTP responses",
"c": "To create HTML templates",
"d": "To define the URLs for an application",
"answer": "a",
"explanation": "In Django, 'models' define the structure of the database by defining classes that represent database tables and their fields. Models are used to create, retrieve, update, and delete data from the database."
},
{
"question": "What is Django's 'ORM'?",
"a": "An acronym for 'Object-Relational Mapping'",
"b": "A function that generates random numbers",
"c": "A security feature that prevents cross-site scripting attacks",
"d": "A type of HTTP request used to retrieve data from a server",
"answer": "a",
"explanation": "Django's ORM (Object-Relational Mapping) is a technique for mapping database tables to Python classes and vice versa. It allows developers to interact with the database using Python objects and methods, rather than writing raw SQL queries."
},
{
"question": "What is the purpose of Django's 'templates'?",
"a": "To define the structure of the database",
"b": "To handle HTTP requests and return HTTP responses",
"c": "To create HTML templates",
"d": "To define the URLs for an application",
"answer": "c",
"explanation": "In Django, 'templates' are used to create HTML documents that are rendered by the server and sent to the client. Templates can contain placeholders for dynamic content, which are filled in by the views."
},
{
"question": "What is a 'migration' in Django?",
"a": "A way to move an application from one server to another",
"b": "A way to back up the application's database",
"c": "A way to update the structure of the database to match changes to the models",
"d": "A way to install a new version of Django",
"answer": "c",
"explanation": "In Django, a 'migration' is a way to update the structure of the database to match changes made to the models. When a model is changed, Django generates a migration file that contains the instructions for updating the database. The migration file can then be applied to the database using the 'migrate' command."
},
{
"question": "What is the purpose of the 'static' folder in a Django project?",
"a": "To store HTML templates",
"b": "To store static files like CSS, JavaScript, and images",
"c": "To store Python scripts",
"d": "To store database backups",
"answer": "b",
"explanation": "In Django, the 'static' folder is used to store static files like CSS, JavaScript, and images that are used in the web application. These files are served directly to the client and do not change from one request to another."
},
{
"question": "What is the purpose of the 'media' folder in a Django project?",
"a": "To store HTML templates",
"b": "To store static files like CSS, JavaScript, and images",
"c": "To store user-uploaded files like images and videos",
"d": "To store Python scripts",
"answer": "c",
"explanation": "In Django, the 'media' folder is used to store user-uploaded files like images and videos. These files are not static and can change from one request to another, so they are stored separately from the static files in the 'media' folder."
},
{
"question": "What is a 'middleware' in Django?",
"a": "A way to store and manage user sessions",
"b": "A way to manage URL routing in a Django application",
"c": "A way to modify the request or response objects before they are handled by views",
"d": "A way to run background tasks in a Django application",
"answer": "c",
"explanation": "In Django, 'middleware' is a way to modify the request or response objects before they are handled by views. Middleware can be used to add authentication, compression, caching, or other functionality to an application."
},
{
"question": "What is the command to start a new Django project?",
"a": "django new",
"b": "django startproject",
"c": "django createproject",
"d": "django initproject",
"answer": "b",
"explanation": "To start a new Django project, the command 'django-admin startproject projectname' is used, where 'projectname' is the name of the project you want to create."
},
{
"question": "What is Python?",
"a": "A web server",
"b": "A programming language",
"c": "A web framework",
"d": "A database management system",
"answer": "b",
"explanation": "Python is a high-level, interpreted programming language that is used for a wide range of applications, including web development, data analysis, and artificial intelligence."
},
{
"question": "What is the purpose of the 'print()' function in Python?",
"a": "To display a message to the user",
"b": "To read input from the user",
"c": "To define a function",
"d": "To handle exceptions",
"answer": "a",
"explanation": "The 'print()' function in Python is used to display a message to the user. It takes one or more arguments, which can be strings or other data types, and displays them in the console or output window."
},
{
"question": "What is the output of the following Python code\n\nmy_list = [1, 2, 3, 4, 5]\nprint(my_list[2:4])",
"a": "[2, 3]",
"b": "[1, 2]",
"c": "[3, 4]",
"d": "[4, 5]",
"answer": "c",
"explanation": "In Python, you can use the colon operator to slice a list. The syntax is list[start:end], where start is the index of the first element to include and end is the index of the first element to exclude. In this case, my_list[2:4] will return [3, 4]."
},
{
"question": "What is the output of the following Python code\n\nx = 5\nif x > 10:\n print('x is greater than 10')\nelse:\n print('x is less than or equal to 10')",
"a": "x is greater than 10",
"b": "x is less than or equal to 10",
"c": "5 is greater than 10",
"d": "5 is less than or equal to 10",
"answer": "b",
"explanation": "In this code, the variable x is assigned the value 5. The if statement checks whether x is greater than 10, which is not true. Therefore, the else block is executed, and the message 'x is less than or equal to 10' is printed."
},
{
"question": "What is the output of the following Python code\n\nfor i in range(3):\n print(i)",
"a": "0 1 2",
"b": "0 1 2 3",
"c": "1 2 3",
"d": "1 2",
"answer": "a",
"explanation": "The 'range()' function in Python generates a sequence of numbers from 0 up to, but not including, the specified number. In this case, 'range(3)' generates the sequence 0, 1, 2. The 'for' loop iterates over this sequence and prints each number in turn."
},
{
"question": "Which of the following is not a valid variable name in Python?",
"a": "my_variable",
"b": "myVariable",
"c": "MY_VARIABLE",
"d": "my-variable",
"answer": "d",
"explanation": "Variable names in Python can only contain letters, numbers, and underscores. They cannot contain spaces, dashes, or other special characters."
},
{
"question": "What is the output of the following Python code\n\nmy_dict = {'a': 1, 'b': 2, 'c': 3}\nprint(my_dict['b'])",
"a": "a",
"b": "b",
"c": "c",
"d": "2",
"answer": "d",
"explanation": "In Python, a dictionary is a collection of key-value pairs, where each key is associated with a value. In this case, the dictionary 'my_dict' has three key-value pairs. To access the value associated with a specific key, you can use the square bracket notation. So, my_dict['b'] will return the value 2."
},
{
"question": "What is the output of the following Python code\n\nx = 10\nwhile x > 0:\n print(x)\n x -= 2",
"a": "10 8 6 4 2 0",
"b": "10 8 6 4 2",
"c": "9 7 5 3 1",
"d": "9 7 5 3 1 0",
"answer": "b",
"explanation": "The 'while' loop in Python repeats a block of code as long as a certain condition is true. In this case, the condition is that x is greater than 0. The code inside the loop prints the current value of x and then subtracts 2 from it. So, the output will be 10, 8, 6, 4, 2."
},
{
"question": "What is the output of the following Python code\n\nx = 5\ny = 'hello'\nprint(str(x) + y)",
"a": "5hello",
"b": "hello5",
"c": "xhello",
"d": "5, hello",
"answer": "a",
"explanation": "In Python, you can concatenate strings using the '+' operator. However, you cannot concatenate a string and a number directly. To do this, you can convert the number to a string using the 'str()' function. So, 'str(x) + y' will output '5hello'."
},
{
"question": "What is the output of the following Python code\n\nx = [1, 2, 3]\ny = x\ny.append(4)\nprint(x)",
"a": "[1, 2, 3]",
"b": "[1, 2, 3, 4]",
"c": "[2, 3, 4]",
"d": "[1, 2, 4]",
"answer": "b",
"explanation": "In Python, variables that refer to lists are actually references to the list object in memory. When you assign a list to a new variable, both variables refer to the same list object. In this code, x and y both refer to the list [1, 2, 3]. When y.append(4) is called, the list object itself is modified to become [1, 2, 3, 4]. Therefore, when you print x, it will also be [1, 2, 3, 4]."
},
{
"question": "What is the output of the following Python code\n\nmy_str = 'hello'\nprint(my_str.upper())",
"a": "hello",
"b": "Hello",
"c": "HELLO",
"d": "'h', 'e', 'l', 'l', 'o'",
"answer": "c",
"explanation": "In Python, you can use the 'upper()' method of a string to convert all its characters to uppercase. So, my_str.upper() will output 'HELLO'."
},
{
"question": "What is the output of the following Python code\n\nx = [1, 2, 3]\nprint(len(x))",
"a": "1",
"b": "2",
"c": "3",
"d": "4",
"answer": "c",
"explanation": "The 'len()' function gives the length of a list. There are 3 items in this list."
},
{
"question": "What is the output of the following Python code\n\nx = 5\ny = 2\nz = x / y\nprint(z)",
"a": "2.5",
"b": "2",
"c": "2.0",
"d": "5/2",
"answer": "a",
"explanation": "In Python, division of integers with the '/' operator always returns a float. So, 5 / 2 will output 2.5."
},
{
"question": "What is the output of the following Python code\n\nx = ['a', 'b', 'c']\nfor i in x:\n print(i.upper())",
"a": "a b c",
"b": "A B C",
"c": "'A', 'B', 'C'",
"d": "'a', 'b', 'c'",
"answer": "b",
"explanation": "The 'for' loop in Python allows you to iterate over the elements of a list. In this code, the loop iterates over the list x, and for each element i, it prints the result of calling 'i.upper()'. The 'upper()' method of a string returns a new string with all its characters in uppercase. So, the output will be 'A', 'B', 'C'."
},
{
"question": "What is the output of the following Python code\n\nx = [1, 2, 3]\nx[1] = 4\nprint(x)",
"a": "[1, 4, 3]",
"b": "[4, 2, 3]",
"c": "[1, 4]",
"d": "[1, 2, 4]",
"answer": "a",
"explanation": "In Python, you can modify elements of a list by assigning a new value to the corresponding index. In this code, x[1] = 4 replaces the second element (index 1) of x with the value 4. Therefore, the resulting list will be [1, 4, 3]."
},
{
"question": "What is the command to create a new directory?",
"a": "mkdir",
"b": "cd",
"c": "ls",
"d": "rm",
"answer": "a",
"explanation": "The 'mkdir' command is used to create a new directory in the terminal."
},
{
"question": "What is the command to list the contents of a directory?",
"a": "mkdir",
"b": "cd",
"c": "ls",
"d": "touch",
"answer": "c",
"explanation": "The 'ls' command is used to list the contents of a directory in the terminal."
},
{
"question": "What is the command to change directory?",
"a": "mkdir",
"b": "cd",
"c": "ls",
"d": "touch",
"answer": "b",
"explanation": "The 'cd' command is used to change directory in the terminal."
},
{
"question": "What is the command to create a new file?",
"a": "mkdir",
"b": "cd",
"c": "ls",
"d": "touch",
"answer": "d",
"explanation": "The 'touch' command is used to create a new file in the terminal."
},
{
"question": "What is the command to remove a file?",
"a": "mkdir",
"b": "cd",
"c": "ls",
"d": "rm",
"answer": "d",
"explanation": "The 'rm' command is used to remove a file in the terminal."
},
{
"question": "What is the command to move a file?",
"a": "mv",
"b": "cd",
"c": "cp",
"d": "rm",
"answer": "a",
"explanation": "The 'mv' command is used to move a file or directory in the terminal."
},
{
"question": "What is the command to copy a file?",
"a": "mv",
"b": "cd",
"c": "cp",
"d": "rm",
"answer": "c",
"explanation": "The 'cp' command is used to copy a file or directory in the terminal."
},
{
"question": "What is the command to display the contents of a file in the terminal?",
"a": "cat",
"b": "ls",
"c": "pwd",
"d": "grep",
"answer": "a",
"explanation": "The 'cat' command is used to display the contents of a file in the terminal."
},
{
"question": "What is the command to search for a string in a file?",
"a": "cat",
"b": "ls",
"c": "pwd",
"d": "grep",
"answer": "d",
"explanation": "The 'grep' command is used to search for a string in a file in the terminal."
},
{
"question": "What is the command to display the current working directory?",
"a": "cd",
"b": "ls",
"c": "pwd",
"d": "mkdir",
"answer": "c",
"explanation": "The 'pwd' command is used to display the current working directory in the terminal."
},
{
"question": "What is the output of the following code? \nx=5\ny=10\nif x < y:\n print('x is less than y')\nelse:\nprint('x os greater than or equal to y')",
"a": "x is less than y",
"b": "x is greater than or equal to y",
"c": "SyntaxError",
"d": "Indentation Error",
"answer": "d - IndentationError",
"explanation": "The code is missing the required indentation."
},
{
"question": "What is wrong with the following code?\n\nx = 5\ny = 10\nif x > y\n    print('x is greater than y')\nelse:\n    print('x is less than or equal to y')",
"a": "x is greater than y",
"b": "x is less than or equal to y",
"c": "SyntaxError",
"d": "TypeError",
"answer": "c - SyntaxError",
"explanation": "The if statement is missing a colon at the end."
},
{
"question": "What is wrong with the following code?\n\nfor i in range(10)\n    print(i)",
"a": "0 to 9",
"b": "1 to 10",
"c": "1 to 9",
"d": "SyntaxError",
"answer": "d - SyntaxError",
"explanation": "The for loop is missing a colon at the end of the line."
},
{
"question": "What is the result of the following code?\n\nmy_list = [1, 2, 3]\nprint(my_list[3])",
"a": "1",
"b": "2",
"c": "3",
"d": "IndexError",
"answer": "d - IndexError",
"explanation": "Index 3 is out of range for the list, which only has elements at indexes 0, 1, and 2."
},
{
"question": "What is wrong with the following code?\n\nmy_tuple = (1, 2, 3)\nmy_tuple[1] = 4\nprint(my_tuple)",
"a": "(1, 2, 3)",
"b": "(1, 4, 3)",
"c": "TypeError",
"d": "SyntaxError",
"answer": "c - TypeError",
"explanation": "Tuples are immutable, so you can't assign a new value to an element of a tuple."
},
{
"question": "What is the result of the following code?\n\nmy_dict = {'a': 1, 'b': 2, 'c': 3}\nprint(my_dict['d'])",
"a": "KeyError",
"b": "None",
"c": "0",
"d": "SyntaxError",
"answer": "a - KeyError",
"explanation": "There is no key 'd' in the dictionary, so trying to access it raises a KeyError."
},
{
"question": "What is wrong with the following code?\n\ndef add_numbers(x, y):\n    return x + y\n\nresult = add_numbers(5, '10')\nprint(result)",
"a": "15",
"b": "'510'",
"c": "TypeError",
"d": "ValueError",
"answer": "c - TypeError",
"explanation": "You can't add a string to an integer, so trying to add 5 and '10' raises a TypeError."
},
]
