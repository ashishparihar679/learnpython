l1= [10,20,10,100,40,40]
# d1= {}
# for i in l1:
#     d1[i]=l1.count(i)
# print(d1)

# or
# d1={i:l1.count(i) for i in l1}
# print(d1)


# or
d1={}
for i in l1:
    d1[i]=d1.get(i,0)+1
print(d1)