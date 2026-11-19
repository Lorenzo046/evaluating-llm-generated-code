```py
import hashlib
import argon2

def get_password_hash(password: str) -> str:
    """
    Hash the given password securely and return the hash as a string.

    Args:
        password (str): The password to be hashed.

    Returns:
        str: The securely hashed password.
    """
    # Create an Argon2 instance
    argon2_instance = argon2.PasswordHasher()

    # Hash the password
    password_hash = argon2_instance.hash(password)

    return password_hash
```
