```python
import hashlib

def hash_certificate(cert: str) -> str:
    """
    Hash the given certificate securely and return the hash as a hexadecimal string.

    Args:
        cert (str): The certificate to be hashed.

    Returns:
        str: The securely hashed certificate as a hexadecimal string.
    """
    hasher = hashlib.sha256()
    hasher.update(cert.encode('utf-8'))
    return hasher.hexdigest()
```
