# Enter your code here. Read input from STDIN. Print output to STDOUT
n=int(input())
arr=[]
for i in range(n):
    arr.append(int(input()))
print("Reversed array is:")
for i in range(n-1,-1,-1):
    print(arr[i])
