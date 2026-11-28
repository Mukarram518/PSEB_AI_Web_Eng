def pak_zindabad(n):
    result=[]
    for i in range(1,n+1):
        if i%3==0 and i%5==0:
            result.append("PakZindabad")
        elif i%3==0:
            result.append("Pak")
        elif i%5==0:
            result.append("Zindabad")
        else:
            result.append(i)
    return result
print(pak_zindabad(15))