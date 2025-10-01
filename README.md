# Todo CLI App

A simple command-line todo list application in Python that saves your todos to a JSON file.

## Features
- List todos
- Add a todo
- Mark a todo as done
- Remove a todo

## Setup

1. **Create a virtual environment (recommended):**
   *(only if not already activated)*:
   Open a terminal in this directory and run:

   ```bash
   python -m venv venv
   ```

2. **Activate the virtual environment**

   ```bash
   source venv/Scripts/activate
   ```

3. **Install dependencies:**

   ```bash
   pip install -r requirements.txt
   ```

   (No external dependencies are required for this app, but this step ensures your environment is ready.)


## Usage

- List todos:
  ```bash
  python todo.py list
  ```
- Add a todo:
  ```bash
  python todo.py add "Buy milk"
  ```
- Mark as done:
  ```bash
  python todo.py done 1
  ```
- Remove a todo:
  ```bash
  python todo.py remove 1
  ```

Todos are saved in `todos.json` in the same directory.

## Running Tests

To run the edge case tests, use:

```bash
python test_edge_cases.py
```

If all tests pass, you will see:

```
Edge case tests passed.
```
