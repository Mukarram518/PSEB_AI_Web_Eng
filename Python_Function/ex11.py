def is_prime(n):
    """Check if a number is prime."""
    if n <= 1:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True
print(is_prime(4))

def primes_up_to_n(n):
    """Return a list of prime numbers up to n."""
    return [i for i in range(2, n + 1) if is_prime(i)]

print(primes_up_to_n(30))