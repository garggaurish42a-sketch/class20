list=[10,4,6,3,9,2,5]
print(f"original list:{list}")
count=0
for i in list:
    count+=i
avg=count/len(list)
print(f"sum={count}")
print(f"average={avg}")
list.sort()
print(f"smallest number:{list[0]}")
print(f"largest number:{list[-1]}")