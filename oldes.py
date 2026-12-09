# Enter your code here. Read input from STDIN. Print output to STDOUT
n=int(input())
arr=list(map(int,input().split()))
print(f"Youngest={min(arr)}")
print(f"Oldest={max(arr)}")
