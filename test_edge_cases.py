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

def test_add_and_list():
    reset_todos()
    subprocess.run(['python', 'todo.py', 'add', 'Test task'], capture_output=True, text=True)
    result = subprocess.run(['python', 'todo.py', 'list'], capture_output=True, text=True)
    assert "Test task" in result.stdout

def test_complete_todo():
    reset_todos()
    subprocess.run(['python', 'todo.py', 'add', 'Complete me'], capture_output=True, text=True)
    result = subprocess.run(['python', 'todo.py', 'done', '1'], capture_output=True, text=True)
    assert "Todo marked as complete." in result.stdout

def test_remove_todo():
    reset_todos()
    subprocess.run(['python', 'todo.py', 'add', 'Remove me'], capture_output=True, text=True)
    result = subprocess.run(['python', 'todo.py', 'remove', '1'], capture_output=True, text=True)
    assert "Todo removed." in result.stdout

def test_unknown_command():
    result = subprocess.run(['python', 'todo.py', 'foobar'], capture_output=True, text=True)
    assert "Unknown command." in result.stdout

def test_usage_no_args():
    result = subprocess.run(['python', 'todo.py'], capture_output=True, text=True)
    assert "Usage:" in result.stdout

if __name__ == "__main__":
    test_remove_nonexistent()
    test_add_empty_todo()
    test_mark_done_on_empty_list()
    test_add_and_list()
    test_complete_todo()
    test_remove_todo()
    test_unknown_command()
    test_usage_no_args()
    print("Edge case tests passed.")