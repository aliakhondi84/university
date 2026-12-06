import sys
a = int(sys.argv[1])
b = int(sys.argv[2])
i = 1
bmm = 1
while i <= a and i <= b:

    if a % i == 0 and b % i == 0:
        bmm = i
    i = i + 1

kmm = a*b//bmm
print("BMM =", bmm)
print("KMM =", kmm)