# Enter your code here. Read input from STDIN. Print output to STDOUT
row=int(input())
col=int(input())
res=[]
arr=[]
for i in range(0,row):
    arr.append(list(map(int,input().split())))
for i in range(0,row):
    count=0
    for j in range(0,col):
        if arr[i][j]==1:
            count+=1
    res.append([count,i])
max_val=max(res, key=lambda r: r[0] )
print(f"Row {max_val[1]+1} has maximum number of 1's")
