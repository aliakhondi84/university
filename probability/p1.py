import math
red=int(input("red: "))
blue=int(input("blue: "))
yellow=int(input("yellow: "))
k=int(input("number of selected balls: "))
n=red+blue+yellow
if k>n or k<0:
    print("error")
else:
    total=math.comb(n,k)
    sum_p=0
    print("Total cases:",total)
    print("----------------------")
    for r in range(red,-1,-1):
        for b in range(blue,-1,-1):
            y=k-r-b
            if 0<=y<=yellow:
                h=math.comb(red,r)*math.comb(blue,b)*math.comb(yellow,y)
                P=h/total*100
                sum_p+=P
                print("Red:",r)
                print("Blue:",b)
                print("Yellow:",y)
                print("Number of cases:",h)
                print("Probability:",P,"%")
                print("----------------------")
    print("Total probability:",sum_p,"%")