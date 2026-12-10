n=int(input())
arr=[]
count=0
for i in range(n):
    arr.append(list(map(int,input().split())))
for i in range(n):
    for j in range(n):
        if arr[i][j]==0:
            count+=1
if count<n*n-count:
    print("Matrix is not a Sparse Matrix")
else:
    print("Matrix is a Sparse Matrix")
