
import re

def check_password_strength(password):
    \"""Checks the strength of a password based on simple criteria.\"""
    score = 0
    if len(password) >= 8: score += 1
    if re.search(r'[A-Z]', password): score += 1
    if re.search(r'[a-z]', password): score += 1
    if re.search(r'\d', password): score += 1
    if re.search(r'[^A-Za-z0-9]', password): score += 1
    
    if score == 5: return "Very Strong"
    if score >= 4: return "Strong"
    if score >= 3: return "Moderate"
    return "Weak"

if __name__ == "__main__":
    print(f"Strength of 'password': {check_password_strength('password')}")
    print(f"Strength of 'StrongPass123!': {check_password_strength('StrongPass123!')}")
