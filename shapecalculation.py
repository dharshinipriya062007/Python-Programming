import math
side=int(input())
length=int(input())
width=int(input())
radius=int(input())
base1=int(input())
side2=int(input())
base2=int(input())
print(f"Perimeter of Square:{4*side}")
print(f"Perimeter of Rectangle:{2*(length+width)}")
circle=int(2*math.pi*radius*100)/100
print(f"Perimeter of Circle:{circle}")
print(f"Perimeter of Triangle:{side2+base1+base2}")
