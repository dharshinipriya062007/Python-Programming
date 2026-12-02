a=int(input())
b=int(input())
c=a*b
if c>5000:
    dis=(c*10)/100
    print(f"The discount is Rs.{dis:.2f}")
    print(f"The net revenue is Rs.{(c-dis):.2f}")
else:
    print("The discount is Rs.0")
    print(f"The net revenue is Rs.{(a*b):.2f}")
