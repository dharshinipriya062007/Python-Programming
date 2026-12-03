qua=int(input())
dis=int(input())
if qua<=0 or dis<=0:
    print("Invalid Input")
else:
    ans=(qua/dis)*100
    print("Liters/100KM")
    print(f"{ans:.2f}")
    ans1=(dis*0.6214)/(qua*0.2642)
    print("Miles/gallons")
    print(f"{ans1:.2f}")
