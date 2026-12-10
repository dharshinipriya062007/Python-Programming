row=int(input())

arr=[]


for i in range(0,row):
    r=[]
    for j in range(0,row):
        r.append(int(input()))
    arr.append(r)
print("Array elements are:")
for i in range(0,row):
    
    for j in range(0,row):
        print(arr[i][j],end=" ")
    print("")
print("Transpose matrix is:")
for i in range(0,row):
    for j in range(0,row):
        print(arr[j][i],end=" ")
    print("")
