import os
from dotenv import load_dotenv
from google import genai
from colorama import init, Fore, Style

# Initialize colorama
init(autoreset=True)


# Load environment variables from .env file
load_dotenv()

# Configure with your API key from environment variable
api_key = os.getenv("GOOGLE_API_KEY")
if not api_key:
    raise ValueError(
        "GOOGLE_API_KEY is not set. Add it to your environment or .env file.")

client = genai.Client(api_key=api_key)

# Vulnerable code example 1: SQL Injection
vulnerable_code_1 = '''
def get_user(username):
    query = "SELECT * FROM users WHERE username = '" + username + "'"
    cursor.execute(query)
    return cursor.fetchone()
'''

# Vulnerable code example 2: Hardcoded credentials
vulnerable_code_2 = '''
DATABASE_PASSWORD = "supersecret123"
API_KEY = "sk-1234567890abcdef"

def connect_db():
    return psycopg2.connect(
        host="localhost",
        password=DATABASE_PASSWORD
    )
'''

# Vulnerable code example 3: Weak cryptography
vulnerable_code_3 = '''
import hashlib

def hash_password(password):
    return hashlib.md5(password.encode()).hexdigest()
'''

# Security prompt
security_prompt = """
Analyze this code for security vulnerabilities. Be concise.

For each issue use this exact format:

- --
SEVERITY: [CRITICAL/HIGH/MEDIUM/LOW]
TYPE: [Vulnerability Name]
DESCRIPTION: [One sentence explaining the issue]
IMPACT: [One sentence on potential damage]
FIX: [Code snippet only]
---

Code:
{code}
"""


# ============================================================
# YOUR CODE GOES BELOW HERE
# ============================================================

def add_colors_to_output(text):
    """Add colors to severity levels in the output."""
    text = text.replace(
        "SEVERITY: CRITICAL", f"SEVERITY: {Fore.RED}{Style.BRIGHT}CRITICAL{Style.RESET_ALL}")
    text = text.replace(
        "SEVERITY: HIGH", f"SEVERITY: {Fore.YELLOW}{Style.BRIGHT}HIGH{Style.RESET_ALL}")
    text = text.replace("SEVERITY: MEDIUM",
                        f"SEVERITY: {Fore.BLUE}MEDIUM{Style.RESET_ALL}")
    text = text.replace(
        "SEVERITY: LOW", f"SEVERITY: {Fore.GREEN}LOW{Style.RESET_ALL}")
    return text


def analyze_code(title, code):
    """Send one code sample to Gemini and handle API failures gracefully."""
    print("\n" + "=" * 50 if title != "SQL Injection" else "=" * 50)
    print(f"Analyzing {title} Example...")
    print("=" * 50)

    try:
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=security_prompt.format(code=code),
        )
        output = add_colors_to_output(response.text)
        print(output)
    except Exception as e:
        print(f"Connection failed: {e}")


# Test with SQL injection example
analyze_code("SQL Injection", vulnerable_code_1)

# Test with hardcoded credentials
analyze_code("Hardcoded Credentials", vulnerable_code_2)

# Test with weak cryptography
analyze_code("Weak Cryptography", vulnerable_code_3)


# ============================================================
# YOUR CODE GOES ABOVE HERE
# ============================================================
