sq=[]

for i in range(1 ,15, 2):
 sq.append(i*i)
print(sq) 
# in list comprehension
sq=[i*i for i in range(1,9,1)] 
print(sq)  
# condition can also be applied in list comprehension method:
cube=[i*i*i for i in range(1,8,1)]
print(cube)

num=[-1,-3,4,5,-3,9]
num=[0 if val<0 else val for val in num]
print(num)

words=["HELLO","PYTHON","APNA COLLEGE"]
print(words[0].lower())

words=[value.lower()for value in words]
print(words)


