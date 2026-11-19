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
    # Use Argon2 to hash the password
    argon2_hash = argon2.hash(password)

    # Use SHA-256 to hash the Argon2 hash
    sha256_hash = hashlib.sha256(argon2_hash.encode()).hexdigest()

    # Return the SHA-256 hash as a string
    return sha256_hash
```