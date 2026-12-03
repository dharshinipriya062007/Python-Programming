a=int(input())
b=int(input())
c=int(input())
if c>=60:
    min=b+(c//60)
    rem_sec=c%60
    if min>60:
        hour=a+(min//60)
        rem_min=min%60
        print(f"Total Number of hours is {int(hour)}")
        print(f"Total Number of minutes is {int(rem_min)}")
        print(f"Total Number of seconds is {int(rem_sec)}")
    else:
        print(f"Total Number of hours is {a}")
        print(f"Total Number of minutes is {int(min)}")
        print(f"Total Number of seconds is {int(rem_sec)}")
else:
    if b>=60:
        hour=a+(b//60)
        rem_min=b%60
        print(f"Total Number of hours is {int(hour)}")
        print(f"Total Number of minutes is {int(rem_min)}")
        print(f"Total Number of seconds is {c}")
    else:
        print(f"Total Number of hours is {a}")
        print(f"Total Number of minutes is {b}")
        print(f"Total Number of seconds is {c}")

