def  is_even(n):
    if n%2==0:
        return True
    else:
        return False
def is_prime(n):
    if n<2:
        return False
    for i in range(2,int(n**0.5)+1):
        if n%i==0:
            return False
    return True
def  digit_sum(n):
    return sum(int(digit) for digit in str(n))  
def number_digits(n):
    return len(str(n))
def palindrome(n):
    return str(n)==str(n)[::-1]
def analyze(n):
    even=is_even(n)
    prime=is_prime(n)
    sum_of_digits=digit_sum(n)
    number_of_digits=number_digits(n)
    is_palindrome=palindrome(n)
    return even,prime,number_of_digits,is_palindrome,sum_of_digits

print(analyze(121))