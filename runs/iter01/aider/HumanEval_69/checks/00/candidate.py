def search(lst):
    from collections import Counter

    # Count the frequency of each integer in the list
    frequency = Counter(lst)

    # Find integers with frequency >= their value
    valid_integers = [num for num, freq in frequency.items() if freq >= num]

    # Return the greatest valid integer, or -1 if none exist
    return max(valid_integers) if valid_integers else -1
