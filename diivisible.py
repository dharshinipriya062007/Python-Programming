# Enter your code here. Read input from STDIN. Print output to STDOUT
n=int(input())
arr=list(map(int,input().split()))
div=int(input())
res=[]
for i in range(len(arr)):
    if arr[i]%div==0:
        res.append(arr[i])

print(f"The elements that are divisible by {div} is ",*res)
print(f"The Count of the value that is divisible by {div} is {len(res)}")
print(f"The Sum of value that is divisible by {div} is {sum(res)}")
