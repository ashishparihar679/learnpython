#wap using srecursion to convert first letter to uppercase in every string present in a list 

def capitalize(msg):
    res = []
    if len(msg) == 0:
        return res 
    res.append(msg[0].title())
    return res + capitalize(msg[1:])

msg =['python','recursion','programing','is','always','awesome']
# ['Python','Recursion','Programing','Is','Always','Awesome']
print(capitalize(msg))

