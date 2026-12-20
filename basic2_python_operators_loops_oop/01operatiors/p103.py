import re
a = "charlie and the chocolate fact"
b = "ayushi.jain@gmail.com"
c = "hello"
d = "xyz, yz, xyzz, xyyz, xxzzy, zyz, xx"

# match = re.search(r"\.",b)
# print (match)
mat = re.findall(r"l",c)
print(mat)

mat = re.search(r"^ayu",b)
print(mat)