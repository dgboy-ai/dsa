l = [1,4,2,0,5,0]
start = len(l)-1

for i in range(len(l)-1,-1,-1):
    if l[i]!=0:
        l[i],l[start]=l[start],l[i]
        start-=1

print(l)