def det2(a):
    result=0
    for j in range(2):
        result +=(-1)**j *a[0][j]*(a[1][1-j])
    return result
def det3(a):
    result=0
    for j in range(3):
        b=[[a[i][k] for k in range(3) if k !=j]
        for i in range(1,3)]
        result +=(-1)**j *a[0][j]*det2(b)
    return result
def det4(a):
    result=0
    for j in range(4):
        b=[[a[i][k] for k in range(4) if k !=j]
        for i in range(1,4)]
        result +=(-1)**j *a[0][j]*det3(b)
    return result
def det5(a):
    result=0
    for j in range(5):
        b=[[a[i][k] for k in range(5) if k !=j]
        for i in range(1,5)]
        result +=(-1)**j *a[0][j]*det4(b)
    return result
def det6(a):
    result=0
    for j in range(6):
        b=[[a[i][k] for k in range(6) if k !=j]
        for i in range(1,6)]
        result +=(-1)**j *a[0][j]*det5(b)
    return result
def det7(a):
    result=0
    for j in range(7):
        b=[[a[i][k] for k in range(7) if k !=j]
        for i in range(1,7)]
        result +=(-1)**j *a[0][j]*det6(b)
    return result
def det8(a):
    result=0
    for j in range(8):
        b=[[a[i][k] for k in range(8) if k !=j]
        for i in range(1,8)]
        result +=(-1)**j *a[0][j]*det7(b)
    return result
def det9(a):
    result=0
    for j in range(9):
        b=[[a[i][k] for k in range(9) if k !=j]
        for i in range(1,9)]
        result +=(-1)**j *a[0][j]*det8(b)
    return result
def det10(a):
    result=0
    for j in range(10):
        b=[[a[i][k] for k in range(10) if k !=j]
        for i in range(1,10)]
        result +=(-1)**j *a[0][j]*det9(b)
    return result

a=[ [2,3,1,2,1,1,4,3,5,2],
    [1,4,3,5,2,1,4,3,5,2],
    [3,2,5,4,3,1,4,3,5,2],
    [4,6,2,3,1,1,4,3,5,2],
    [7,3,4,1,2,1,4,3,5,2],
    [0,0,0,0,0,1,0,0,0,0],
    [0,0,0,0,0,0,1,0,0,0],
    [0,0,0,0,0,0,0,1,0,0],
    [0,0,0,0,0,0,0,0,1,0],
    [0,0,0,0,0,0,0,0,0,1] ]
print("det:",det10(a))