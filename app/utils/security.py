from pwdlib import PasswordHash

# Initialize PasswordHash with the recommended Argon2 settings
password_hash = PasswordHash.recommended()

def hash_password(password: str) -> str:
    """Generate a secure hash from a plain text password."""
    return password_hash.hash(password)

def verify_password(plain_password: str, hashed_password: str) -> bool:
    """Verify a plain text password against a stored hash."""
    return password_hash.verify(plain_password, hashed_password)
