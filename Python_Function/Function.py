# def square(num):
#     return num **2
# num1=square(5)
# num2=square(10)
# def add(num1, num2):
#     print( num1 + num2)

# add(num1, num2)
# def sum_all(*args): 
#   print(args)
#   return sum(args)

# # print(sum_all("ali", "reza", "mohammad"))
# print(sum_all(1, 2, 3, 4, 5))
def num(n):
    if n == 0:
        return 1
    else:
        return n * num(n-1) 
fact = num(5)
print(fact)