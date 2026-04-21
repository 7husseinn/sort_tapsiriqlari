#sort and search techniques
#1 buble
#i-en qiragin serhedlerini tapir
#j ise yerleri deyisdirir
#en boyukleri en saga atir
"""def buble(list1):
    for i in range(len(list1)):
        for j in range(len(list1)-1-i):
            if list1[j]>list1[j+1]:
                list1[j],list1[j+1]=list1[j+1],list1[j]
    return list1
list1=[int(x) for x in input().split()]
print(buble(list1))"""
#2 selection sort
#i en basdaki serhedleri tapir
#i_min en kicik ededi tapit indekse gore
#i ve i_min ilk serhedeki yerlerini deyisir
#en kicikleri sola atir
"""def slctn(list1):
    for i in range(len(list1)):
        i_min=i
        for j in range(i+1,len(list1)):
            if list1[j]<list1[i_min]:
                i_min=j
        list1[i_min],list1[i]=list1[i],list1[i_min]
    return list1
list1=[int(x) for x in input().split()]
print(slctn(list1))"""
#3 quick sort(en cox istfd olnnn ve en serfeli)
"""def quicks(list1):
    k=len(list1)
    if k<=1:
        return list1
    p=list1[k//2]
    l=[x for x in list1 if x<p]
    m=[x for x in list1 if x==p]
    r=[x for x in list1 if x>p]
    return quicks(l)+m+quicks(r)
list1=[int(x) for x in input().split()]
print(quicks(list1))"""
#4 binary search(en cox istfd olnn search metodu)
"""def binary_search(x,a):
    l=0
    r=len(a)-1
    count=0
    while l<=r:
        m=(l+r)//2
        if x>a[m]:
            l=m+1
            count+=1
        elif x<a[m]:
            r=m-1
            count+=1
        else:
            count+=1
            return f"{x} siyahida a[{m}]-cidir ve {count} defe yoxlanilib"
    return f"bele element yoxdur"
a=list(map(int,input("siyahinin elementlerini daxil edin: ").split()))
x=int(input("ededi daxil edin :"))
print(binary_search(x,a))"""
#tapsiriqlar
#1
"""import random
a=[random.randint(0,5) for i in range(10)]
print(a)
x=int(input("axtarilan ededi daxil edin: "))
def my_buble(a):
    for i in range(len(a)):
        for j in range(len(a)-i-1):
            if a[j]>a[j+1]:
                a[j],a[j+1]=a[j+1],a[j]
    return a
new=my_buble(a)
def my_binary(x,new):
    l=0
    r=len(new)-1
    k=False
    while l<=r:
        m=(l+r)//2
        if x<new[m]:
            r=m-1
        elif x>new[m]:
            l=m+1
        else:
            k=True
            print(f"a[{m}]={x}",sep=" ")
    if not k:
        return f"tapilmadi"
print(my_binary(x,new))"""
#2
def rqm_cem(a):
    for i in range(len(a)):
        summ=0
        k=a[i]
        while k>0:
            summ+=k%10
            k//=10
        a[i]=summ
    return a
def slctn(a):
    for i in range(len(a)):
        i_max=i
        for j in range(i+1,len(a)):
            if a[j]>a[i_max]:
                i_max=j
        a[i_max],a[i]=a[i],a[i_max]
    return a
def yrn_qym(a,new):
    for i in range(len(new)):
        for j in range(len(a)):
            summ=rqm_cem(a[j])
            if summ==new[i]:
                t=a[j]
                new[i]=t
    return new
a=list(map(int,input().split()))
cem=rqm_cem(a)
new=slctn(cem)
newest=yrn_qym(a,new)
print(newest)


        


    














