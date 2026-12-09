print("MULTIPLICATION TABLE FROM 1 TO 10")
for i in range(1,11):
    for j in range (1,11):
        print(i*j,end="\t")
    print()

print("STAR PYRAMID PATTERN")
for i in range(1,6):
    for j in range(5-i):
        print(" ",end="")
    for k in range(2*i-1):
        print("*",end="")
    print()        
