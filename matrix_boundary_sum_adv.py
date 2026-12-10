row=int(input())
col=int(input())
sum1=0
arr=[]
for i in range(0,row):
    arr.append(list(map(int,input().split())))
for i in range(0,row):
    for j in range(0,col):
        if i==row-1 or j==0 or j==col-1 or i==0:
            sum1+=arr[i][j]
print(f"Sum of boundary is {sum1}")
    
