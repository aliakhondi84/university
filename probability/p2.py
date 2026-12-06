counts = [0] * 19
number = 0

for tas1 in range(1, 7):
    for tas2 in range(1, 7):
        for tas3 in range(1, 7):

            total = tas1 + tas2 + tas3
            counts[total] += 1
            number += 1

print("Total states:", number)
print("-------------------------")

for i in range(3, 19):

    p = counts[i] / number * 100

    print("sum =", i, "count:", counts[i],
          "p:", round(p, 2), "%")

