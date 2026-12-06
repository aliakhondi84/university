import sys 
a=int(sys.argv[1])
b=int(sys.argv[2])
x=a
y=b

while y !=0:
    r =  x % y
    x = y
    y = r
BMM = x
KMM = (a*b) // BMM
print("BMM:",BMM)
print("KMM:",KMM)
