# Enter your code here. Read input from STDIN. Print output to STDOUT
n=int(input())
arr=list(map(int,input().split()))
door=int(input())
found=False
for i in range(len(arr)):
    if arr[i]==door:
        print(f"Door Number is {i:03d}-DN")
        found=True
        break
if not found:
    print("-1")
        
