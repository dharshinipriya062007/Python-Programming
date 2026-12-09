# Enter your code here. Read input from STDIN. Print output to STDOUT
n=int(input())
arr=[]
for i in range(n):
    arr.append(int(input()))
max_val=0
for i in range(n):
    if arr[i]>max_val:
        max_val=arr[i]
print(f"Max={max_val}")
