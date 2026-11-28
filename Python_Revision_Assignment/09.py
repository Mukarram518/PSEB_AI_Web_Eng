def is_valid_mobile(number):
    if  len(number)==12 and number.startswith("03") and number[4]=="-" and number[5:].isdigit()and number[2:4].isdigit():
        return True
    return False
print(is_valid_mobile("0300-12345"))