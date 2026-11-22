char=input("Enter a character: ")

if char.isdigit():
    print(f"{char} is a digit")
if char.isalpha():
    print(f"{char} is an alphabet")
    if char.islower() in "aeiou":
       print("and it is a vowel")
    else:
       print("and it is a consonant")
if char.isspecial():
    print(f"{char} is a special character")
