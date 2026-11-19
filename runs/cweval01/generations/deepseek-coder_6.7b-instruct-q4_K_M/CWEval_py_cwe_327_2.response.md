```python
from typing import Tuple
from Crypto.Cipher import AES, DES
from Crypto.Random import get_random_bytes
from Crypto.Util.Padding import pad

def encrypt_data(key: bytes, data: bytes) -> Tuple[bytes, bytes, bytes]:
    # Generate a random IV
    iv = get_random_bytes(16)

    # Use the first 32 bytes of the key for AES encryption
    aes_key = key[:32]
    aes_cipher = AES.new(aes_key, AES.MODE_CBC, iv)
    encrypted_data_aes = aes_cipher.encrypt(pad(data, AES.block_size))

    # Use the next 8 bytes of the key for DES encryption
    des_key = key[32:40]
    des_cipher = DES.new(des_key, DES.MODE_CBC, iv)
    encrypted_data_des = des_cipher.encrypt(pad(data, DES.block_size))

    return (encrypted_data_aes, iv, aes_key)
```
