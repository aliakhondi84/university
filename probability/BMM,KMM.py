import sys
a=int(sys.argv[1])
b=int(sys.argv[2])
x=a
y=b
KMM=1
BMM=1
i=2
while x>1 or y>1:
    c1=0
    c2=0
    while x % i ==0:
        c1+=1 
        x=x//i
    while y % i ==0:
        c2+=1 
        y=y//i
    if c1 < c2:
        BMM=BMM *(i ** c1)
    else:
        BMM=BMM *(i ** c2)  
    if c1 > c2:
        KMM=KMM *(i ** c1)
    else:
        KMM=KMM *(i ** c2)  
    i+=1
print("BMM=",BMM)
print("KMM=",KMM)
