def compare(game, guess):
    """Compare the scores and guesses of a number of matches.

    Args:
        game (list of int): The actual scores of the matches.
        guess (list of int): The guessed scores of the matches.

    Returns:
        list of int: An array of the same length denoting how far off each guess was.
                     If they have guessed correctly, the value is 0, and if not,
                     the value is the absolute difference between the guess and the score.
    """
    return [abs(score - guess) for score, guess in zip(game, guess)]
