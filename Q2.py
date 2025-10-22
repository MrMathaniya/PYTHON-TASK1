list=(6,5,8,9,6,3,4,8,5,2,1,7,0,5,6,9,8,7,1,0,2,8,7,4,2,2,6,8,4,4,2,6,6,8,5)
unique=[]
for i in list:
    if i not in unique:
        unique.append(i)

print(unique)

# output
# [6, 5, 8, 9, 3, 4, 2, 1, 7, 0]