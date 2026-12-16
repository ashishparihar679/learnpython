n = int(input("n: "))
l1 = []
for i in range(n):
    val=input(f"val {i+1}: ")
    try:
        l1.append(int(val))
    except:
        try:
            l1.append(float(val))
        except:
            try:
                l1.append(complex(val))
            except:
                l1.append(val)
            
print(l1)

