def cycpattern_check(a, b):
    """You are given 2 words. You need to return True if the second word or any of its rotations is a substring in the first word
    cycpattern_check("abcd","abd") => False
    cycpattern_check("hello","ell") => True
    cycpattern_check("whassup","psus") => False
    cycpattern_check("abab","baa") => True
    cycpattern_check("efef","eeff") => False
    cycpattern_check("himenss","simen") => True
    """
    if not b:
        return False
    
    # Generate all rotations of the second word
    rotations = [b[i:] + b[:i] for i in range(len(b))]
    
    # Check if any rotation is a substring of the first word
    for rotation in rotations:
        if rotation in a:
            return True
    
    return False

# Example usage:
if __name__ == '__main__':
    print(cycpattern_check("abcd", "abd"))  # False
    print(cycpattern_check("hello", "ell"))  # True
    print(cycpattern_check("whassup", "psus"))  # False
    print(cycpattern_check("abab", "baa"))  # True
    print(cycpattern_check("efef", "eeff"))  # False
    print(cycpattern_check("himenss", "simen"))  # True
