import re, math
from colorama import Fore, Style


SPECIAL_CHARACTERS = r"[!@#$%^&*(),.?\":{}|<>]"


def analyze_password(password: str):
    #analyze the complete password
    entropy = calculate_entropy(password)
    # modern GPU: 10^10 hashes por segundo
    crack_time_seconds = (2**entropy) / 10**10

    results = {
        "length": len(password) >= 12,
        "uppercase": bool(re.search(r"[A-Z]", password)),
        "lowercase": bool(re.search(r"[a-z]", password)),
        "number": bool(re.search(r"\d", password)),
        "special": bool(re.search(SPECIAL_CHARACTERS, password)),
        "entropy": entropy,
        "crack_time": get_readable_time(crack_time_seconds)        
    }

    return results

def calculate_entropy(password: str):
    #Define the size of the pool of character, Entropy
    pool_size = 0
    if any(c.islower() for c in password): pool_size += 26
    if any(c.isupper() for c in password): pool_size += 26
    if any(c.isdigit() for c in password): pool_size += 10
    if any(re.search(SPECIAL_CHARACTERS, c) for c in password): pool_size += 32
    
    if pool_size == 0: return 0
    
    # Get the entropy (Shannon)
    entropy = len(password) * math.log2(pool_size)
    return entropy

def get_readable_time(seconds):
    if seconds < 60: return f"{seconds:.2f} seconds"
    minutes = seconds / 60
    if minutes < 60: return f"{minutes:.2f} minutes"
    hours = minutes / 60
    if hours < 24: return f"{hours:.2f} hours"
    days = hours / 24
    if days < 365: return f"{days:.2f} days"
    return f"{days/365:.2f} years"
    
    return seconds