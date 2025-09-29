a=0
while a<100:
    b=0
    while b<400:
        if(a+b)%2==0:
            print('*', end=' ')
        b+=1
    print()
    a+=1