from analyzer import analyze_password, check_password_breach
from colorama import init, Fore, Style

init(autoreset=True)

def print_result(name: str, passed: bool):
    symbol = f"{Fore.GREEN}✓" if passed else f"{Fore.RED}✗"
    print(f"{symbol} {Style.RESET_ALL}{name}")

def main():
    print(f"{Fore.CYAN}{'=' * 40}")
    print("Password Strength Analyzer v1.2 by alanucleshn")
    print(f"{'=' * 40}")

    password = input("\nEnter the password to analyze: ")
    result = analyze_password(password)

    print("\n" + "-" * 20 + " Complexity Analysis " + "-" * 20)
    print_result("Minimum 12 characters", result["length"])
    print_result("Contains uppercase letters", result["uppercase"])
    print_result("Contains lowercase letters", result["lowercase"])
    print_result("Contains numbers", result["number"])
    print_result("Contains special characters", result["special"])

    print("\n" + "-" * 20 + " Estimated Security " + "-" * 20)
    print(f"Calculated entropy: {result['entropy']:.2f} bits")
    
    # Lógica de colores para el tiempo de crackeo
    color = Fore.RED if result['entropy'] < 60 else Fore.GREEN
    print(f"Estimated time to crack: {color}{result['crack_time']}")

    #Leaked or no
    print("\n" + "-" * 20 + " Security Check " + "-" * 20)
    is_breached = check_password_breach(password)

    if is_breached is True:
        print(f"{Fore.RED}⚠️ WARNING! This password has appeared in known data breaches.")

    elif is_breached is False:
        print(f"{Fore.GREEN}✓ This password does not appear in known breach databases.")

    else:
        print(f"{Fore.YELLOW}⚠️ Unable to verify the password against the breach database. Please check your internet connection.")

if __name__ == "__main__":
    main()  