from analyzer import analyze_password


def print_result(name: str, passed: bool):

    symbol = "✓" if passed else "✗"

    print(f"{symbol} {name}")


def main():

    print("=" * 40)
    print("Password Strength Analyzer v1.0 by alanucleshn")
    print("=" * 40)

    password = input("\nEnter your password: ")

    result = analyze_password(password)

    print("\nAnalysis\n")

    print_result("Minimum 12 characters", result["length"])
    print_result("Uppercase letter", result["uppercase"])
    print_result("Lowercase letter", result["lowercase"])
    print_result("Number", result["number"])
    print_result("Special character", result["special"])


if __name__ == "__main__":
    main()