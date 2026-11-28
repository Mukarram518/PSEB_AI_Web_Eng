def check_guesses(secret: int, guesses: list[int], max_tries: int = 5) -> str:
    # Only check up to max_tries guesses
    for attempt, guess in enumerate(guesses[:max_tries], start=1):
        if guess == secret:
            return f"Won in {attempt} tries"

    return f"Lost, the number was {secret}"


# Test cases
print(check_guesses(7, [3, 9, 7]))
# Output: 'Won in 3 tries'

print(check_guesses(7, [1, 2, 3, 4, 5, 7]))
# Output: 'Lost, the number was 7'