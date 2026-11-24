nums=[3,5,3,8,5,3,9,5,5]

a=[]

most_frequent=0
most_frequent_count=0

for i in nums:
     if nums.count(i)>most_frequent_count:
         most_frequent=i         
         most_frequent_count=nums.count(i)

for i in nums:
     if i not in a:
         a.append(i)

print("Counts:", a)
print ("Most frequent number:",most_frequent,"with count:",most_frequent_count)