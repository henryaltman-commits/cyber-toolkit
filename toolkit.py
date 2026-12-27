import hashlib
import math
import secrets
import string

GREEN = "\033[92m"
CYAN = "\033[96m"
YELLOW = "\033[93m"
RED = "\033[91m"
RESET = "\033[0m"
BOLD = "\033[1m"

WORDLIST = [
    "123456", "password", "123456789", "qwerty", "12345",
    "12345678", "111111", "123123", "admin", "letmein",
    "welcome", "iloveyou", "monkey", "dragon", "passw0rd",
    "football", "baseball", "shadow", "master", "superman",
    "trustno1", "qwerty123", "abc123", "password1", "hunter2"
]

def calculate_entropy(password: str) -> float:
    pool = 0
    if any(c.islower() for c in password):
        pool += 26
    if any(c.isupper() for c in password):
        pool += 26
    if any(c.isdigit() for c in password):
        pool += 10
    if any(c in string.punctuation for c in password):
        pool += len(string.punctuation)
    if pool == 0 or len(password) == 0:
        return 0.0
    return round(len(password) * math.log2(pool), 2)

def estimate_crack_time(entropy: float) -> str:
    guesses_per_sec = 10_000_000_000
    seconds = (2 ** entropy) / guesses_per_sec
    if seconds < 1:
        return "Instant (< 1 second)"
    elif seconds < 60:
        return f"{int(seconds)} seconds"
    elif seconds < 3600:
        return f"{int(seconds // 60)} minutes"
    elif seconds < 86400:
        return f"{int(seconds // 3600)} hours"
    elif seconds < 31536000:
        return f"{int(seconds // 86400)} days"
    else:
        years = seconds / 31536000
        if years > 1_000_000_000:
            return "Billions of years"
        return f"{int(years):,} years"

def analyze_password():
    pwd = input(f"\n{CYAN}Enter password to audit:{RESET} ")
    if not pwd:
        print(f"{RED}Empty input.{RESET}")
        return

    entropy = calculate_entropy(pwd)
    crack_time = estimate_crack_time(entropy)

    print(f"\n{BOLD}--- Security Audit Report ---{RESET}")
    if pwd.lower() in WORDLIST:
        print(f"{RED}[!] CRITICAL: Found in common breach wordlist!{RESET}")

    if entropy < 40:
        rating = f"{RED}WEAK{RESET}"
    elif entropy < 65:
        rating = f"{YELLOW}MODERATE{RESET}"
    else:
        rating = f"{GREEN}STRONG{RESET}"

    print(f"Length:        {len(pwd)} characters")
    print(f"Entropy:       {entropy} bits")
    print(f"Strength:      {rating}")
    print(f"GPU Crack Est: {crack_time}")

def hash_text():
    text = input(f"\n{CYAN}Enter text to hash:{RESET} ").encode("utf-8")
    print(f"\n{BOLD}--- Cryptographic Hashes ---{RESET}")
    print(f"{YELLOW}MD5 (Legacy):{RESET}  {hashlib.md5(text).hexdigest()}")
    print(f"{GREEN}SHA-256:{RESET}       {hashlib.sha256(text).hexdigest()}")
    print(f"{CYAN}SHA-512:{RESET}       {hashlib.sha512(text).hexdigest()}")

def generate_password():
    try:
        length = int(input(f"\n{CYAN}Password length (12-64, default 16):{RESET} ") or 16)
        length = max(8, min(64, length))
    except ValueError:
        length = 16

    alphabet = string.ascii_letters + string.digits + "!@#$%^&*()-_=+"
    pwd = "".join(secrets.choice(alphabet) for _ in range(length))
    entropy = calculate_entropy(pwd)
    print(f"\n{GREEN}Generated Password:{RESET} {BOLD}{pwd}{RESET}")
    print(f"Entropy:            {entropy} bits ({estimate_crack_time(entropy)})")

def dictionary_attack_demo():
    target = input(f"\n{CYAN}Paste a SHA-256 hash to test against wordlist:{RESET} ").strip().lower()
    if len(target) != 64:
        print(f"{RED}Invalid SHA-256 hash (must be 64 hex characters).{RESET}")
        return

    print(f"{YELLOW}Scanning built-in breach wordlist ({len(WORDLIST)} entries)...{RESET}")
    for attempts, word in enumerate(WORDLIST, start=1):
        digest = hashlib.sha256(word.encode("utf-8")).hexdigest()
        if digest == target:
            print(f"{RED}[+] MATCH FOUND in {attempts} attempts!{RESET}")
            print(f"Plaintext: {BOLD}{word}{RESET}")
            return
    print(f"{GREEN}[-] No match found in common wordlist.{RESET}")

def main():
    while True:
        print(f"\n{GREEN}{BOLD}================================================")
        print("   CYBER-TOOLKIT v2.0 // PASSWORD & HASH CLI    ")
        print(f"================================================{RESET}")
        print("1. Audit Password Strength & Entropy")
        print("2. Generate Cryptographic Hashes (SHA-256 / SHA-512)")
        print("3. Generate Cryptographically Secure Password")
        print("4. SHA-256 Dictionary Attack Demo (Educational)")
        print("5. Exit")

        choice = input(f"\n{CYAN}Select an option [1-5]:{RESET} ").strip()
        if choice == "1":
            analyze_password()
        elif choice == "2":
            hash_text()
        elif choice == "3":
            generate_password()
        elif choice == "4":
            dictionary_attack_demo()
        elif choice == "5":
            print(f"{GREEN}Exiting toolkit. Stay secure.{RESET}")
            break
        else:
            print(f"{RED}Invalid option. Pick 1-5.{RESET}")

if __name__ == "__main__":
    main()
