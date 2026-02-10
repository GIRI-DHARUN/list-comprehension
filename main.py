a = int(input())
b = int(input())
c = int(input())

# creating a list

list = [[x, y, z] 
for x in range(a+1)
for y in range(b+1)
for z in range(c+1)]

print(list)
