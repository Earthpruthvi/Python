# Python Functions – Complete Beginner Guide

## 1. What is a Function in Python?

A function is a reusable block of code designed to perform a specific task.

Instead of writing the same code repeatedly, we can define a function once and call it whenever required.

Functions help us write clean, organised, reusable and maintainable code.

### Two Important Principles of Functions

Functions are based on two important programming principles:

#### 1. Abstraction

Abstraction means hiding unnecessary implementation details and showing only the essential functionality to the user.

**Example:**

Think about using an ATM.

- We insert our card.
- Enter our PIN.
- Select the withdrawal option.
- Enter the amount.

We don't need to understand the internal banking process to withdraw money.

Similarly, in Python, we can call a function without knowing all the internal steps written inside it.

```python
def calculate_total(a, b):
    result = a + b
    return result

print(calculate_total(10, 20))
```

We simply call the function and get the result without repeating its internal logic.

#### 2. Decomposition

Decomposition means breaking a large or complex problem into smaller, manageable tasks.

Each task can be handled by a separate function.

**Example: Student Marks Management System**

Instead of writing the entire program in one block, we can divide it into smaller functions:

```python
def collect_marks():
    # Collect student marks
    pass

def calculate_total():
    # Calculate total marks
    pass

def calculate_average():
    # Calculate average marks
    pass

def display_result():
    # Display student results
    pass
```

Each function performs a specific task.

**Benefits of Decomposition:**
- Makes code easier to understand.
- Makes debugging easier.
- Avoids writing everything in one large block.
- Allows us to reuse individual functions.

---

## 2. Components of a Function

A Python function consists of several components.

### General Syntax

```python
def function_name(parameters):
    """Optional docstring"""
    # Function body
    return result
```

Let's understand each component.

### 1. def Keyword

`def` is a Python keyword used to define a function.

Example:

```python
def greet():
    print("Hello!")
```

### 2. Function Name

The function name identifies the function.

Example:

```python
def greet():
```

Here, `greet` is the function name.

**Naming rules:**
- Function names should be meaningful.
- They can contain letters, numbers and underscores.
- They cannot start with a number.
- Python function names are case-sensitive.
- By convention, use lowercase letters and underscores (snake_case).

Examples:

```python
greet_user()
calculate_salary()
get_student_marks()
```

### 3. Parentheses ()

Opening and closing parentheses are used when defining a function and when calling it.

Parameters are written inside the parentheses when required.

Example:

```python
def greet(name):
    print(name)
```

Here, `name` is the parameter.

A function can also be defined without parameters:

```python
def greet():
    print("Hello!")
```

### 4. Parameters

Parameters are variables listed inside the parentheses of a function definition.

They receive input values when the function is called.

Example:

```python
def greet(name):
    print(f"Hello, {name}!")
```

Here, `name` is a parameter.

### 5. Colon (:)

A colon is used at the end of the function definition to indicate the beginning of the function body.

Example:

```python
def greet(name):
```

### 6. Docstring

A docstring is a string written inside a function, class or module to explain its purpose.

It is generally written using triple double quotes (`""" """`) immediately after the function definition.

Example:

```python
def greet(name):
    """Display a greeting message for the given user."""
    print(f"Hello, {name}!")
```

**Why are docstrings important?**

- Explain what a function does.
- Help other developers understand your code.
- Improve code documentation.
- Can be accessed using Python's `help()` function or `function_name.__doc__`.

Example:

```python
print(greet.__doc__)
```

### 7. Function Body

The function body contains the statements and instructions that perform the actual task.

The function body must be indented.

Example:

```python
def greet(name):
    print(f"Hello, {name}!")
    print("Welcome to Python.")
```

The two `print()` statements are part of the function body.

### 8. return Keyword

The `return` keyword sends a result from the function back to the place where it was called.

Example:

```python
def add_numbers(a, b):
    result = a + b
    return result
```

The function returns the calculated result to its caller.

**Important:** A function without an explicit return statement returns `None` by default.

### 9. Function Call

A function call means executing a function by using its name followed by parentheses.

Example:

```python
def greet(name):
    print(f"Hello, {name}!")

# Function call
greet("Pruthvi")
```

Here:
- `greet` is the function name.
- `"Pruthvi"` is the argument.
- The function executes and displays the greeting.

**Output:**

```text
Hello, Pruthvi!
```

---

## 3. Parameters vs Arguments

| Parameters | Arguments |
|---|---|
| Variables defined in a function definition. | Actual values passed during a function call. |
| Receive input values. | Provide input values. |
| Example: `name` | Example: `"Pruthvi"` |

Example:

```python
def greet(name):  # name is a parameter
    print(f"Hello, {name}!")

greet("Pruthvi")  # "Pruthvi" is an argument
```

---

## 4. Python Function Examples

The following Python files demonstrate different function concepts:

| File | Concept |
|---|---|
| `01_basic_functions.py` | Defining and calling functions |
| `02_return_values.py` | Returning values from functions |

Each program has its own practical example and explanation.

---

## 5. Key Takeaways

- Functions are reusable blocks of code.
- Abstraction hides unnecessary implementation details.
- Decomposition breaks complex problems into smaller tasks.
- `def` defines a function.
- Parameters receive input values.
- Arguments provide actual values.
- Docstrings explain the purpose of functions.
- The function body contains the instructions.
- `return` sends results back to the caller.
- Function calls execute the function.



### Exercise 1: Greeting a User

**Objective:** Create a function that accepts a user's name and displays a greeting message.

**Concepts covered:**
- Function definition using `def`.
- Function name and parameters.
- Docstrings.
- Function body.
- Function calling.
- Arguments.

**Sample output:**

```text
Hello, Pruthvi!
Welcome to Python Functions.
Hello, Earth!
Welcome to Python Functions.
```

**Learning outcome:** Understand how to define a function, document it using a docstring, pass arguments and execute it through a function call.