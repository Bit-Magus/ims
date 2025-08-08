import os
import sys

def get_password_with_asterisks(prompt="Enter your password: "):
    password = ""
    print(prompt, end="", flush=True)
    while True:
        char = get_char()
        if char in ("\r", "\n"):
            print()
            break
        elif char == "\b" or ord(char) == 127:
            if len(password) > 0:
                password = password[:-1]
                sys.stdout.write("\b \b")
                sys.stdout.flush()
        else:
            password += char
            sys.stdout.write("*")
            sys.stdout.flush()
    return password

def get_char():
    if os.name == "nt":  # For Windows
        import msvcrt
        return msvcrt.getch().decode("utf-8")
    else:  # For Unix/Linux/Mac
        import tty
        import termios
        fd = sys.stdin.fileno()
        old_settings = termios.tcgetattr(fd)
        try:
            tty.setraw(sys.stdin.fileno())
            char = sys.stdin.read(1)
        finally:
            termios.tcsetattr(fd, termios.TCSADRAIN, old_settings)
        return char
