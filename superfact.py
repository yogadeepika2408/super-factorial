num=int(input('enter a number'))
result=1
i=1
while i<=num:
    fact=1
    j=1
    while j<=i:
        fact*=j
        j+=1
    result*=fact
    i+=1
print(result)