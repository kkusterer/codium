import os
import time
import webbrowser
import platform
from datetime import datetime

running = True
can_shutdown = True

MAX_CONTENT = 256

class Node:
    def __init__(self, name, is_dir):
        self.name = name
        self.is_dir = is_dir
        self.content = ""
        self.parent = None
        self.children = []

def cmd_search(args):
    if not args:
        print("Usage: search <query>")
        return
    
    query = args.replace(" ", "+")
    url = "https://www.google.com/search?q=" + query

    webbrowser.open(url)
    print(f"Searching the web for: {args}")

def add(x, y):
    return x + y

def subtract(x, y):
    return x - y

def multiply(x, y):
    return x * y

def divide(x, y):
    if y == 0:
        return "Error! Division by zero."
    return x / y

def cmd_calc(agu):
    def calculator():
        print("Select operation:")
        print("1. Add")
        print("2. Subtract")
        print("3. Multiply")
        print("4. Divide")

        while True:
            choice = input("Enter choice (1/2/3/4): ")

            if choice in ['1', '2', '3', '4']:
                num1 = float(input("Enter first number: "))
                num2 = float(input("Enter second number: "))

                if choice == '1':
                    print(f"{num1} + {num2} = {add(num1, num2)}")
                elif choice == '2':
                    print(f"{num1} - {num2} = {subtract(num1, num2)}")
                elif choice == '3':
                    print(f"{num1} * {num2} = {multiply(num1, num2)}")
                elif choice == '4':
                    print(f"{num1} / {num2} = {divide(num1, num2)}")
            else:
                print("Invalid input")

            next_calculation = input("Do you want to perform another calculation? (yes/no): ")
            if next_calculation.lower() != 'yes':
                break

    calculator()


def clear_screen():
    os.system("cls" if os.name == "nt" else "clear")

def cmd_hi(aug):
    print("you found an easter egg")
    print("thislinehasnospaces")

def shutdown_os():
    clear_screen()
    print("Shutting down KalebOS...")
    try:
        #opens the history txt file in the "os" file system on my coumputer. to have open in the main file sysem change to : with open("history.txt", "a") as file:
        with open("/home/kaleb/codium/os/history.txt", "a") as file:
            file.write(f"OS SHUTDOWN at {datetime.now()}" "\n")      
    except:
        ()
    time.sleep(3)
    clear_screen()

def find_child(dir_node, name):
    for child in dir_node.children:
        if child.name == name:
            return child
    return None

def add_child(parent, child):
    if len(parent.children) < 16:
        parent.children.append(child)
        child.parent = parent
    else:
        print(f"Error: too many children in {parent.name}")


root = Node("", True)
current_dir = root

readme = Node("readme.txt", False)
readme.content = "Welcome to KalebOS \nType 'help' to see commands"
add_child(root, readme)

authors = Node("authors.txt", False)
authors.content = "The authors shall be listed as such:\nName, Email, what thay did\nKaleb Kusterer, kkusterer@students.vlhs.com, main dev"
add_child(root, authors)

config = Node("config.txt", False)
config.content = "test" " " "test2"
add_child(root, config)


def cmd_exit(args):
    global can_shutdown
    if can_shutdown == True:
        global running
        shutdown_os()
        running = False 
    if can_shutdown == False:
        print("can not shutdown the os")
        with open("/home/kaleb/codium/os/history.txt", "a") as file:
            file.write(f"ATTEMEPTED OS SHUTDOWN at {datetime.now()}, THE REQUEST WAS DENIED." "\n")  


def cmd_permarunon(args):
    global can_shutdown
    can_shutdown = False
   
def cmd_permarunoff(args):
    global can_shutdown
    can_shutdown = True

def cmd_clear(args):
    clear_screen()


def cmd_encode(args):
    while True:
        choice = input("encode(1), decode(2), quit(0): ")
        if choice not in ["0", "1", "2"]:
            print("Please choose 1, 2, or 0.")
            continue
        if choice == "0":
            break

        try:
            key = int(input("Enter key: "))
        except ValueError:
            print("key must be a number")
            continue

        text = input("Enter string: ")
        result = ""

        if choice == "1":
            for c in text:
                if c == " ":
                    result += " "
                elif c.isupper():
                    result += chr((ord(c) - ord('A') + key) % 26 + ord('A'))
                elif c.islower():
                    result += chr((ord(c) - ord('a') + key) % 26 + ord('a'))
                else:
                    result += c
            print("Encoded string:", result)
        else:
            for c in text:
                if c == " ":
                    result += " "
                elif c.isupper():
                    result += chr((ord(c) - ord('A') - key + 26) % 26 + ord('A'))
                elif c.islower():
                    result += chr((ord(c) - ord('a') - key + 26) % 26 + ord('a'))
                else:
                    result += c
            print("Decoded string:", result)


def cmd_info(args):
    os_name = os.name
    release_date = platform.release()
    system_name = platform.system()
    processor_name = platform.processor()
    architecture_details = platform.architecture()

    print(f"OS name: {os_name}")
    print(f"Release date: {release_date}")
    print(f"system: {system_name}")
    print(f"processor: {processor_name}")
    print(f"architecture details: {architecture_details}")

def cmd_ls(args):
    for c in current_dir.children:
        print(c.name + ("/" if c.is_dir else ""), end="  ")
    print()

def cmd_cd(args):
    global current_dir
    if not args:
        current_dir = root
        return
    if args == "..":
        if current_dir.parent:
            current_dir = current_dir.parent
        return
    next_dir = find_child(current_dir, args)
    if next_dir and next_dir.is_dir:
        current_dir = next_dir
    else:
        print(f"cd: no such directory: {args}")

def cmd_cat(args):
    if not args:
        print("Usage: cat <file>")
        return
    f = find_child(current_dir, args)
    if f and not f.is_dir:
        print(f.content)
    else:
        print(f"cat: no such file: {args}")

def cmd_touch(args):
    if not args:
        print("Usage: touch <filename>")
        return
    if find_child(current_dir, args):
        print("touch: file already exists")
        return
    add_child(current_dir, Node(args, False))

def cmd_mkdir(args):
    if not args:
        print("Usage: mkdir <dirname>")
        return
    if find_child(current_dir, args):
        print("mkdir: directory already exists")
        return
    add_child(current_dir, Node(args, True))

def cmd_echo(args):
    if not args:
        print("Usage: echo <text> > <file>")
        return
    if ">" not in args:
        print(args)
        return
    text, filename = args.split(">", 1)
    text = text.strip()
    filename = filename.strip()
    f = find_child(current_dir, filename)
    if not f:
        f = Node(filename, False)
        add_child(current_dir, f)
    f.content = text

def cmd_pwd(args):
    path = ""
    n = current_dir
    while n:
        path = "/" + n.name + path
        n = n.parent
    print(path if path != "/" else "/")

def mk_ext_file(args):
    file_name = input("Name of file( only name not [.txt]) : ") or "test"
    file_extention = input("what is the file extention (.txt, .py) : ") or ".txt"
    file = file_name + file_extention
    mode ="w"
    try:
        with open(file, mode) as file:
            file.write(f"{args}" "\n")
    except:
        ()

def cmd_rd_ext_file(args):
    file = args
    mode = "r"
    try:
        with open(file, mode) as file_object:
            content = file_object.read()
            print("file content:")
            print(content)
    except:
        ()

def cmd_mk_ext_file(args):
    if not args:
        print("provide file name with extention")

    else:
        try:
            file_contents = input("file contents: ")
            file = args

            mode ="w"
            with open(file, mode) as file:
                file.write(f"{file_contents}" "\n")
        except:
            () 
def cmd_window(void):
    pygame.init()

    screen = pygame.display.set_mode((600, 500))
    pygame.display.set_caption("Button Example")

    button_color = (0, 150, 255)
    button_rect = pygame.Rect(200, 200, 200, 60)

    font = pygame.font.Font(None, 36)
    button_text = font.render("HI", True, (225, 225, 225))
    button_text_rect = button_text.get_rect(center=button_rect.center)

    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            if event.type == pygame.MOUSEBUTTONDOWN:
                if button_rect.collidepoint(event.pos):
                    print("Button clicked!")

        screen.fill((30, 30, 30))

        pygame.draw.rect(screen, button_color, button_rect)
        screen.blit(button_text, button_text_rect)

        pygame.display.update()

    pygame.quit()

def instant_exit():
    global running
    running = False
    os.system('clear') 

def cmd_run_config(args):
    if args in config.content:
        print("is in config file")
    elif not args:
        print("provide contents")
    else:
        print("is not in config file")

def history_archive_good_input(command_history, arguments):
    try:
        #opens the history txt file in the "os" file system on my coumputer. to have open in the main file sysem change to : with open("history.txt", "a") as file:
        with open("/home/kaleb/codium/os/history.txt", "a") as file:
            file.write(f"{command_history} {arguments}, STATUS: GOOD,  TIME: {datetime.now()}" "\n")      
    except:
        ()
    
def history_archive_bad_input(command_history, arguments):
    try:
        #opens the history txt file in the "os" file system on my coumputer. to have open in the main file sysem change to : with open("history.txt", "a") as file:
        with open("/home/kaleb/codium/os/history.txt", "a") as file:
            file.write(f"{command_history} { arguments}, STATUS: FAILED, TIME: {datetime.now()}" "\n")      
    except:
        ()

def cmd_history_rd(void):
    try:
        with open("history.txt", "r") as file_object:
            content = file_object.read()
            print("file content:")
            print(content)
    except:
        ()

def cmd_delete_history(void):
    delete = input("are you shure you want to delete the history file y/n")
    if delete.lower() == "y":
        try:
            with open("history.txt", "w") as file:
                file.write("")
        except:
            ()
    else:
        print("did not delete history file")

def cmd_help(void):
    print("----------------------------------------------------------------------")
    print("KalebOS Command Guide:")
    print("----------------------------------------------------------------------")
    print("File/Folder Commands:")
    print("  ls                     - List files and folders in current directory")
    print("  cd DIR                 - Change directory to DIR (use '..' to go up)")
    print("  mkdir DIR              - Create a new folder named DIR")
    print("  touch FILE             - Create a new empty file named FILE")
    print("  echo TEXT > FILE       - Write TEXT into FILE (creates if missing)")
    print("  cat FILE               - Show contents of FILE")
    print("  pwd                    - Show the current folder path")
    print("----------------------------------------------------------------------")
    print("Utility Commands:")
    print("  clear                  - Clear the terminal screen")
    print("  exit                   - Exit the os")
    print("  help                   - Shows help menu")
    print("----------------------------------------------------------------------")
    print("Experimental Commands:")
    print("  encode                 - Encode or decode a string using a Caesar cipher")
    print("  search QUERY           - Open your browser and search QUERY on the web")
    print("  info                   - Gives information of you machine and cpu")
    print("  calc                   - opens calaulator")
    print("  permarunon             - prevents the os from being shutdown")
    print("  permarunoff            - lets the os shutdown")
    print("  rd_file NAME OF FILE   - Prints contents form file outside the os")
    print("  mk_file NAME OF FILE   - Makes a file with the content you want outside the os")
    print("  window                 - Opens a window")
    print("  run_config ARG         - Checks if the arg is in the config file")
    print("  rd_history             - Reads teh contetts of the history file")
    print("  delete_history         - Deletes the contents of the history file")
    print("----------------------------------------------------------------------")
    print("Usage Examples:")
    print("  ls")
    print("  cd docs")
    print("  mkdir new_folder")
    print("  touch notes.txt")
    print("  echo Hello World > notes.txt")
    print("  cat notes.txt")
    print("  search Python tutorials")
    print("----------------------------------------------------------------------")


commands = {
    "ls": cmd_ls,
    "cd": cmd_cd,
    "mkdir": cmd_mkdir,
    "touch": cmd_touch,
    "echo": cmd_echo,
    "cat": cmd_cat,
    "hi": cmd_hi,
    "pwd": cmd_pwd,
    "help": cmd_help,
    "exit": cmd_exit,
    "encode": cmd_encode,
    "clear": cmd_clear,
    "search": cmd_search,
    "info": cmd_info,
    "calc": cmd_calc,
    "permarunon": cmd_permarunon,
    "permarunoff": cmd_permarunoff,
    "rd_file": cmd_rd_ext_file,
    "mk_file": cmd_mk_ext_file,
    "window": cmd_window,
    "run_config": cmd_run_config,
    "rd_history": cmd_history_rd,
    "delete_history": cmd_delete_history,

}

def handle_command(input_line):
    parts = input_line.strip().split(" ", 1)
    cmd = parts[0]
    args = parts[1] if len(parts) > 1 else ""
    if cmd in commands:
        commands[cmd](args)
        history_archive_good_input(cmd, args)
    else:
        print(f"* Unknown command: {cmd}")
        history_archive_bad_input(cmd, args)


def main():
    global current_dir
    clear_screen()
    print("Welcome to KalebOS")
    print("Type 'help' for a list of commands.\n")

    while running:
        input_line = input("o KalebOS> ")
        if input_line == "":
            ...
        else:
            handle_command(input_line)

if __name__ == "__main__":
    main()