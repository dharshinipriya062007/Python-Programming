
name=input()
n=int(input())
b=int(input())
print(f"Name of the Student:{name}")
if(n==1 and b>=70):
    print(f"{name} is Eligible for Placement")
elif n>=2 and b>=75:
    print(f"{name} is Eligible for Placement")
else:
    print(f"{name} is Not Eligible for Placement")
