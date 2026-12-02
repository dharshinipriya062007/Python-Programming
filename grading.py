a=input()
b=int(input())
c=int(input())
d=int(input())
e=int(input())
f=int(input())
print(f"Name of the Student:{a}")
print(f"Total Mark:{b+c+d+e+f}")
tot=(b+c+d+e+f)/5
print(f"Average Mark:{tot}")
if tot==100:
    print("Grade Mark:S")
elif tot>=90 :
    print("Grade Mark:A")
elif tot>=80 :
    print("Grade Mark:B")
elif tot>=70 :
    print("Grade Mark:C")
elif tot>=60 :
    print("Grade Mark:D")
elif tot>=50 :
    print("Grade Mark:E")
else:
    print("Grade Mark:Fail")
    
