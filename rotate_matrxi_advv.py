# Enter your code here. Read input from STDIN. Print output to STDOUT
n=int(input())
arr=[]
for i in range(0,n):
    arr.append(list(map(int,input().split())))
print("After Rotation")
for i in range(0,n):
    for j in range(n-1,-1,-1):
        print(arr[j][i],end=" ")
    print("")
