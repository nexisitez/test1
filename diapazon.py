
a=int(input("ot"))
b=int(input("do"))
f=open('perepis.txt', 'r')
for i in f :

    L=i.split()
    L2=L[3].split(".")
    if (a<int(L2[2])) and (int(L2[2])<b):
        print(L[0],L2[2])
f.close()

