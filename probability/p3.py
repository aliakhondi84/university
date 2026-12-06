n=1
while n:
    total = 4 * n

    same = 4 * (n * (n - 1) / 2)
    all_states = total * (total - 1) / 2
    p = same / all_states * 100
    print("Number of pieces per color:", n)
    print("Total pieces: ", total)
    print("Probability:", round(p, 2), "%")
    print("----------------------")
    if 1 <= p <= 2:
        print("Found!")
        break
    if p > 2:
        print("There are no pieces!")
        break
    n += 1
