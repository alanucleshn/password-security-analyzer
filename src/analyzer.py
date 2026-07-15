import re


SPECIAL_CHARACTERS = r"[!@#$%^&*(),.?\":{}|<>]"


def analyze_password(password: str):

    results = {
        "length": len(password) >= 12,
        "uppercase": bool(re.search(r"[A-Z]", password)),
        "lowercase": bool(re.search(r"[a-z]", password)),
        "number": bool(re.search(r"\d", password)),
        "special": bool(re.search(SPECIAL_CHARACTERS, password))
    }

    return results