def encrypt(s):
    """Create a function encrypt that takes a string as an argument and
    returns a string encrypted with the alphabet being rotated. 
    The alphabet should be rotated in a manner such that the letters 
    shift down by two multiplied to two places.
    For example:
    encrypt('hi') returns 'lm'
    encrypt('asdfghjkl') returns 'ewhjklnop'
    encrypt('gf') returns 'kj'
    encrypt('et') returns 'ix'
    """
    result = []
    for char in s:
        if char.isalpha():
            shift = 4
            if char.islower():
                base = ord('a')
            else:
                base = ord('A')
            encrypted_char = chr((ord(char) - base + shift) % 26 + base)
            result.append(encrypted_char)
        else:
            result.append(char)
    return ''.join(result)

# Example usage:
if __name__ == '__main__':
    print(encrypt('hi'))  # Output: 'lm'
    print(encrypt('asdfghjkl'))  # Output: 'ewhjklnop'
    print(encrypt('gf'))  # Output: 'kj'
    print(encrypt('et'))  # Output: 'ix'
