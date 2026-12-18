l1 = [10,3,5,0,2,0,5,0,0]
e=0
o=0
z=0
for i in l1:
    if i%2==0 and i==0:
        e+=1
    if i%2!=0:
        o+=1
    if i==0:
        z+=1
print(f"even : {e} odd : {o} zero : {z}")

