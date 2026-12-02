a=int(input())
b=int(input())
c=int(input())
if a>b and a>c:
    print(f"Number1 is maximum with value of {a:.1f}")
elif b>a and b>c:
    print(f"Number2 is maximum with value of {b:.1f}")
else:
    print(f"Number3 is maximum with value of {c:.1f}")
