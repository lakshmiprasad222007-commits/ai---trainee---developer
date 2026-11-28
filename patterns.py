r=9
c=9
for i in range(r-1,-1,-1):
    for j in range(c-i):
        print(" ",end="")
    for k in range(i*2+1):
        print("*",end="")
    print()    
        
for i in range(1,9):
    for j in range(c-i):
        print(" ",end="")
    for k in range(i*2+1):
        print("*",end="")
    print()    
        

