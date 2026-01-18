ch=0
f=open('perepis.txt', 'r')
for i in f :

    L=i.split()
    L2=L[3].split(".")
    if int(L2[2])<1987:
        ch+=1
        print(L[0],L2[2])
print(ch)
f.close()

