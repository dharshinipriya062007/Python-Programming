n=int(input())
card=list(input())
a_score=0
b_score=0
for i in range(0,len(cards)):
  p=0
  if card[i]==1 :
    p+=4
  elif card[i]==12:
    p+=2
  elif card[i]==13:
    p+=3
  elif card[i]==11:
    p+=1
  if p>0 and i+p<n:
    for j in range(i+1,i+p+1):
      if card[j]>=11:
        p=0
        break

  if i%2==0:
    a_score+=p
    print(f"a score:{a_score}")
  else:
    b_score+=p
    print(f"b score:{b_score}")
        
  
    
