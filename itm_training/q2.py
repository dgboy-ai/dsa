#finding prime and composite numbers from a big number
n = int(input("Enter a number: "))
count_prime=0
count_com=0
primt=False
while n>0:
    num = n%10
    if num==2:
        count_prime+=1
    elif num<2:
        pass
    else:
        for i in range(2,num):
            if num%i==0:
                count_com+=1
                prime=False
                break
            elif num%i!=0:
                prime = True
            else:
                continue
        if prime:
            count_prime+=1
    n//=10
print(f"Prime Numbers: {count_prime}")
print(f"Composite Numbers: {count_com}")