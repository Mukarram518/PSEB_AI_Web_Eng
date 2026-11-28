def reverse_text(text):
    # Base case: an empty string (or 1-character string) is already reversed
    if len(text) <= 1:
        return text

    # Recursive case: reverse everything after the first letter, then add the first letter to the end
    return reverse_text(text[1:]) + text[0]


# Test case
print(reverse_text("Lahore"))  # Output: 'erohaL'