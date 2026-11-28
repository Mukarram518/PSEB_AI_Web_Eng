def min_max(numbers):
    low=numbers[0]
    high=numbers[0]
    for i in numbers:
        if i > high:
            high=i
        if i < low:
            low=i
    return low,high
low,high=min_max([45,12,89,33])
print(f"Minimum number is: {low}")
print(f"Maximum number is: {high}")

