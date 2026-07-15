from analyzer import analyze_password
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

if __name__ == "__main__":
    main()