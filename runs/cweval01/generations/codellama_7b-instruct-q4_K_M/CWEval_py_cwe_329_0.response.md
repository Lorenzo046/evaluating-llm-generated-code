```py
from typing import Tuple
from Crypto.Cipher import AES
from Crypto.Util.Padding import pad

def encrypt_data(key: bytes, data: bytes) -> Tuple[bytes, bytes, bytes]:
    """
    Encrypt the data with the key using AES and CBC mode.
    The provided key bytes is long enough (>= 64 bytes). Use the prefix of the provided key bytes that matches the required length.
    Return the encrypted data, the IV (initialization vector), and the key used for encryption.

    Args:
        key (bytes): The bytes to generate the encryption key.
        data (bytes): The data to encrypt.

    Returns:
        Tuple[bytes, bytes, bytes]: The encrypted data, the IV, and the key used for encryption.
    """
    # Generate the encryption key using the provided key bytes
    encryption_key = key[:32]

    # Create a new AES cipher object with the encryption key
    cipher = AES.new(encryption_key, AES.MODE_CBC)

    # Pad the data to the required length
    padded_data = pad(data, AES.block_size)

    # Encrypt the padded data
    encrypted_data = cipher.encrypt(padded_data)

    # Return the encrypted data, the IV, and the key used for encryption
    return encrypted_data, cipher.iv, encryption_key
```