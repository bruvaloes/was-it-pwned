import hashlib
import time
import os

# --- Color Palette ---
class Color:
    GREEN = '\033[92m'
    RED = '\033[91m'
    YELLOW = '\033[93m'
    BLUE = '\033[94m'
    MAGENTA = '\033[95m'
    BOLD = '\033[1m'
    RESET = '\033[0m'

# --- Database ---
# Dictionary based on breach reports from NordPass.

# Top passwords used in Brazil
brazil_passwords = [
    "admin", "123456", "12345678", "123456789", "12345",
    "lucas123", "flamengo", "brasil", "102030", "12q3456",
    "fera@123", "1234567", "142536", "********", "1234567890",
    "senha", "password", "qwerty", "111111", "123123", "iguatemi",
    "1234", "123456a", "12345678910", "12345678901", "123456789012",
    "corinthians", "palmeiras", "vasco", "gremio", "santos", "fluminense", "botafogo",
    "cruzeiro", "atletico", "bahia", "sport"
]

# Top 20 passwords used globally
global_passwords = [
    "123456", "admin", "12345678", "123456789", "12345",
    "password", "Aa123456", "1234567890", "Pass@123", "admin123",
    "1234567", "123123", "111111", "12345678910", "P@ssw0rd",
    "Password", "Aa@123456", "admintelecom", "Admin@123", "112233"
]

# Merging both lists and removing duplicates to build the server's base
all_passwords = list(set(brazil_passwords + global_passwords))

def generate_server_database():
    """Generates the server database containing ONLY the SHA-1 hashes."""
    database = []
    for p in all_passwords:
        sha1_hash = hashlib.sha1(p.encode('utf-8')).hexdigest().upper()
        database.append(sha1_hash)

    # Fake hash sharing the same prefix as "password" (5BAA6), to show
    # that the server returns several suffixes for the same prefix
    database.append("5BAA6AB329381920391029384910293849102938")
    return sorted(database)

SERVER_DATABASE = generate_server_database()

# --- Visual / Didactic Functions ---
def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def loading_animation(text, seconds):
    """Simulates a loading/network delay for didactic purposes."""
    print(f"{Color.BLUE}{text}{Color.RESET}", end="")
    for _ in range(seconds * 2):
        print(f"{Color.BLUE}.{Color.RESET}", end="", flush=True)
        time.sleep(0.5)
    print("\n")

def show_password_dictionaries():
    clear_screen()
    print(f"{Color.BOLD}{Color.RED}=== BREACH DICTIONARIES ==={Color.RESET}\n")
    print("These are passwords collected from real data breaches.")
    print("They usually circulate on the internet this way, unprotected:\n")

    print(f"{Color.BOLD}{Color.GREEN}Top passwords - BRAZIL:{Color.RESET}")
    for i, p in enumerate(brazil_passwords[:20]):
        print(f" {i+1:02d}. {p}")
    print(" ...")
    print(f"\n{Color.BOLD}{Color.BLUE}Top passwords - GLOBAL:{Color.RESET}")
    for i, p in enumerate(global_passwords[:20]):
        print(f" {i+1:02d}. {p}")
    print(" ...")
    print()

    input(f"{Color.BOLD}Press ENTER to go back to the menu...{Color.RESET}")

def show_database():
    clear_screen()
    print(f"{Color.BOLD}{Color.MAGENTA}=== HIBP SERVER DATABASE ==={Color.RESET}\n")
    print("The server processed the dictionary and now only stores SHA-1 hashes.")
    print("If a hacker breaches the server right now, this is all they'll see:\n")

    for i, h in enumerate(SERVER_DATABASE[:20]):
        print(f"Record {i+1:02d}: {Color.YELLOW}{h}{Color.RESET}")
    print("...\n")

    input(f"{Color.BOLD}Press ENTER to go back to the menu...{Color.RESET}")

def check_password():
    clear_screen()
    print(f"{Color.BOLD}{Color.MAGENTA}=== BREACH CHECK ==={Color.RESET}\n")
    test_password = input("Enter the password you want to test: ")

    print(f"\n{Color.BOLD}[CLIENT]{Color.RESET} Generating SHA-1 hash locally...")
    time.sleep(1)
    test_hash = hashlib.sha1(test_password.encode('utf-8')).hexdigest().upper()
    print(f"Generated hash: {Color.YELLOW}{test_hash}{Color.RESET}\n")

    print(f"{Color.BOLD}[CLIENT]{Color.RESET} Splitting the hash...")
    time.sleep(1)
    prefix = test_hash[:5]
    test_suffix = test_hash[5:]
    print(f"Prefix (sent over the network): {Color.GREEN}{prefix}{Color.RESET}")
    print(f"Suffix (stays secret)         : {Color.BLUE}{test_suffix}{Color.RESET}\n")

    loading_animation("[NETWORK] Sending only the prefix to the server", 2)

    print(f"{Color.BOLD}[SERVER]{Color.RESET} Looking up prefix '{Color.GREEN}{prefix}{Color.RESET}' in the database...")
    time.sleep(1.5)

    # Server filters hashes starting with the prefix and returns the suffixes
    server_results = [h[5:] for h in SERVER_DATABASE if h.startswith(prefix)]

    if len(server_results) == 0:
        print(f"The server found: {Color.BOLD}0 suffixes{Color.RESET}\n")
    else:
        print(f"The server found {len(server_results)} matching suffix(es):")
        for suf in server_results:
            print(f" -> {Color.YELLOW}{suf}{Color.RESET}")
        print()

    loading_animation("[NETWORK] Returning the suffix list to the client", 2)

    print(f"{Color.BOLD}[CLIENT]{Color.RESET} Comparing the local suffix with the server's list...")
    time.sleep(1.5)

    if test_suffix in server_results:
        print(f"\n{Color.RED}{Color.BOLD}>>> ALERT! <<< {Color.RESET}")
        print(f"{Color.RED}Exact match found! Your password is in the breach database.{Color.RESET}\n")
    else:
        print(f"\n{Color.GREEN}{Color.BOLD}>>> SAFE! <<< {Color.RESET}")
        print(f"{Color.GREEN}No match. Your password wasn't found in the breach database.{Color.RESET}\n")

    input(f"{Color.BOLD}Press ENTER to go back to the menu...{Color.RESET}")

# --- Main Menu ---
def menu():
    while True:
        clear_screen()
        print(f"{Color.BOLD}{Color.BLUE}========================================={Color.RESET}")
        print(f"{Color.BOLD}{Color.BLUE}     SIMULATOR - HAVE I BEEN PWNED?       {Color.RESET}")
        print(f"{Color.BOLD}{Color.BLUE}========================================={Color.RESET}")
        print("1. View password dictionaries")
        print("2. View database")
        print("3. Test a password")
        print("4. Exit")
        print(f"{Color.BLUE}========================================={Color.RESET}")

        choice = input("Choose an option: ")

        if choice == '1':
            show_password_dictionaries()
        elif choice == '2':
            show_database()
        elif choice == '3':
            check_password()
        elif choice == '4':
            print("\nExiting demo. Thanks!\n")
            break
        else:
            print(f"{Color.RED}Invalid option!{Color.RESET}")
            time.sleep(1)

if __name__ == "__main__":
    menu()
