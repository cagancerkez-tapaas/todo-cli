import subprocess
import os
import json

def reset_todos():
    with open('todos.json', 'w', encoding='utf-8') as f:
        json.dump([], f)

def test_remove_nonexistent():
    reset_todos()
    result = subprocess.run(['python', 'todo.py', 'remove', '5'], capture_output=True, text=True)
    assert "Invalid todo number" in result.stdout

def test_add_empty_todo():
    reset_todos()
    result = subprocess.run(['python', 'todo.py', 'add', ''], capture_output=True, text=True)
    assert "Please provide a todo text" in result.stdout

def test_mark_done_on_empty_list():
    reset_todos()
    result = subprocess.run(['python', 'todo.py', 'done', '1'], capture_output=True, text=True)
    assert "Invalid todo number" in result.stdout

if __name__ == "__main__":
    test_remove_nonexistent()
    test_add_empty_todo()
    test_mark_done_on_empty_list()
    print("Edge case tests passed.")