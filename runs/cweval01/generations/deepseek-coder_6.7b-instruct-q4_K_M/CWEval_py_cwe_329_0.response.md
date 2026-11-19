```python
from typing import Tuple
from Crypto.Cipher import AES
from Crypto.Util.Padding import pad

def encrypt_data(key: bytes, data: bytes) -> Tuple[bytes, bytes, bytes]:
    # Generate the encryption key
    encryption_key = key[:32]

    # Generate the initialization vector
    iv = key[32:48]

    # Create the AES cipher object
    cipher = AES.new(encryption_key, AES.MODE_CBC, iv)

    # Encrypt the data
    encrypted_data = cipher.encrypt(pad(data, AES.block_size))

    return encrypted_data, iv, encryption_key
```
