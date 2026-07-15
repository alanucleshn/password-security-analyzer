import re 
import math
import hashlib
import requests
from colorama import Fore, Style


SPECIAL_CHARACTERS = r"[!@#$%^&*(),.?\":{}|<>]"


def analyze_password(password: str):
    #analyze the complete password
    entropy = calculate_entropy(password)
    # modern GPU: 10^10 hashes por segundo
    GPU_HASHES_PER_SECOND = 10**10
    crack_time_seconds = (2**entropy) / GPU_HASHES_PER_SECOND

    results = {
        "length": len(password) >= 12,
        "uppercase": bool(re.search(r"[A-Z]", password)),
        "lowercase": bool(re.search(r"[a-z]", password)),
        "number": bool(re.search(r"\d", password)),
        "special": bool(re.search(SPECIAL_CHARACTERS, password)),
        "entropy": entropy,
        "crack_time": format_crack_time(crack_time_seconds)        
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

def format_crack_time(seconds):
    if seconds < 60: return f"{seconds:.2f} seconds"
    minutes = seconds / 60
    if minutes < 60: return f"{minutes:.2f} minutes"
    hours = minutes / 60
    if hours < 24: return f"{hours:.2f} hours"
    days = hours / 24
    if days < 365: return f"{days:.2f} days"
    return f"{days/365:.2f} years"
    
    return seconds

def check_password_breach(password: str) -> bool | None:
    """
    Checks whether a password has appeared in known data breaches using
    the Have I Been Pwned (HIBP) API and the k-anonymity model.

    Returns:
        True:  Password found in a breach.
        False: Password not found.
        None:  Unable to connect to the API.
    """

    # Convert password to SHA-1 hash
    sha1_password = hashlib.sha1(password.encode("utf-8")).hexdigest().upper()

    # Split hash following the k-anonymity protocol
    prefix = sha1_password[:5]
    suffix = sha1_password[5:]

    url = f"https://api.pwnedpasswords.com/range/{prefix}"

    try:
        response = requests.get(url, timeout=5)
        response.raise_for_status()

    except requests.RequestException:
        return None

    # Search for the remaining hash suffix in the API response
    for line in response.text.splitlines():
        hash_suffix, _ = line.split(":")
        if hash_suffix == suffix:
            return True

    return False