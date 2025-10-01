import json
import os
import sys
import configparser
from colorama import init, Fore, Style

# Initialize colorama for colored terminal output
init(autoreset=True)

DATA_FILE = 'todos.json'
CONFIG_FILE = 'config.ini'

def load_todos():
    """Load todos from the JSON file."""
    if not os.path.exists(DATA_FILE):
        return []
    with open(DATA_FILE, 'r', encoding='utf-8') as f:
        return json.load(f)

def save_todos(todos):
    """Save todos to the JSON file."""
    with open(DATA_FILE, 'w', encoding='utf-8') as f:
        json.dump(todos, f, indent=2)

def get_sendgrid_config():
    """Read SendGrid configuration from config.ini."""
    config = configparser.ConfigParser()
    config.read(CONFIG_FILE)
    try:
        api_key = config.get('sendgrid', 'SENDGRID_API_KEY', fallback=None)
        to_email = config.get('sendgrid', 'SENDGRID_TO_EMAIL', fallback=None)
        from_email = config.get('sendgrid', 'SENDGRID_FROM_EMAIL', fallback=None)
    except Exception:
        api_key = to_email = from_email = None
    return api_key, to_email, from_email

def send_email_notification(todo_text):
    """Send an email notification using SendGrid when a new todo is added."""
    api_key, to_email, from_email = get_sendgrid_config()
    if not (api_key and to_email and from_email):
        print(Fore.YELLOW + "SendGrid config not set in config.ini. Skipping email notification.")
        return
    try:
        import sendgrid
        from sendgrid.helpers.mail import Mail
        sg = sendgrid.SendGridAPIClient(api_key)
        message = Mail(
            from_email=from_email,
            to_emails=to_email,
            subject='New Todo Added',
            plain_text_content=f'A new todo was added: {todo_text}'
        )
        response = sg.send(message)
        if response.status_code in (200, 202):
            print(Fore.CYAN + "Email notification sent.")
        else:
            print(Fore.YELLOW + f"Failed to send email: {response.status_code}")
    except Exception as e:
        print(Fore.YELLOW + f"Error sending email: {e}")

def list_todos():
    """Display the list of todos with colored output."""
    todos = load_todos()
    if not todos:
        print(Fore.YELLOW + 'No todos found.')
        return
    for idx, todo in enumerate(todos, 1):
        status = Fore.GREEN + 'x' if todo.get('done') else Fore.RED + ' '
        text_color = Fore.LIGHTBLACK_EX if todo.get('done') else Fore.WHITE
        print(f"{Fore.BLUE}{idx}. [{status}{Fore.RESET}] {text_color}{todo.get('text')}{Style.RESET_ALL}")

def add_todo(text):
    """Add a new todo and send an email notification."""
    todos = load_todos()
    todos.append({'text': text, 'done': False})
    save_todos(todos)
    print(Fore.GREEN + 'Todo added.')
    send_email_notification(text)

def complete_todo(index):
    """Mark a todo as complete by its index."""
    todos = load_todos()
    if index < 1 or index > len(todos):
        print(Fore.RED + 'Invalid todo number.')
        return
    todos[index - 1]['done'] = True
    save_todos(todos)
    print(Fore.CYAN + 'Todo marked as complete.')

def remove_todo(index):
    """Remove a todo by its index."""
    todos = load_todos()
    if index < 1 or index > len(todos):
        print(Fore.RED + 'Invalid todo number.')
        return
    todos.pop(index - 1)
    save_todos(todos)
    print(Fore.MAGENTA + 'Todo removed.')

def print_usage():
    """Print usage instructions."""
    print(Fore.YELLOW + 'Usage: python todo.py [list|add|done|remove] [args]')

def main():
    if len(sys.argv) < 2:
        print_usage()
        return

    cmd = sys.argv[1]
    args = sys.argv[2:]

    if cmd == 'list':
        list_todos()
    elif cmd == 'add':
        todo_text = ' '.join(args).strip() if args else ''
        if not todo_text:
            print(Fore.RED + 'Please provide a todo text.')
            return
        add_todo(todo_text)
    elif cmd == 'done':
        if not args or not args[0].isdigit():
            print(Fore.RED + 'Please provide the todo number to mark as done.')
            return
        complete_todo(int(args[0]))
    elif cmd == 'remove':
        if not args or not args[0].isdigit():
            print(Fore.RED + 'Please provide the todo number to remove.')
            return
        remove_todo(int(args[0]))
    else:
        print(Fore.YELLOW + 'Unknown command.')
        print_usage()

if __name__ == '__main__':
    main()
