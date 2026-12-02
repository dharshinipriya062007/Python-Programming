a=int(input())
b=int(input())
operator=input()
if operator=="+":
    print(f"Addition of two number is {(a+b):.1f}")
elif operator=="-":
    print(f"Subtraction of two number is {(a-b):.1f}")
elif operator=="*":
    print(f"Multilication of two numbe is {(a*b):.1f}")
elif operator=="%":
    print(f"Modulo of two number is {(a%b):.1f}")
elif operator=="/":
    print(f"Division of two number is {(a/b):.1f}")
else:
    print("Invalid Input")
