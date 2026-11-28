def palinfrome(word):
    if word==word[::-1]:
        return True
    else:   
        return False
print(palinfrome("python"))

