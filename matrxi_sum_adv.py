# Enter your code here. Read input from STDIN. Print output to STDOUT
row=int(input())
col=int(input())
arr=[]
sum1=0
for i in range(0,row):
    arr.append(list(map(int,input().split())))
for i in range(0,row):
    for j in range(0,col):
        if i+j==row-1 or i==0 or i==row-1:
            sum1+=arr[i][j]
    
print(f"Sum of Zig-Zag pattern is {sum1}")
