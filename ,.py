#dulpicate
'''
s={1,2,3,4,5,6,5,}
print(s)
'''
#second largest(without sort)
'''
lst=[10,20,30,40,99]
first=second=float('-inf')

for num in lst:
    if num>first:
        second=first
        first=num
    elif num>second and num!=first:
        second=num
        
print(second)
'''
#reverse list(no bulit-in)
'''
lst=[1,2,3,4]
rev=[]
for i in range(len(lst)-1,-1,-1):
    rev.append(lst[i])
print(rev)
'''
#frequency of elements
'''
lst=[1,2,3,1]
freq={}
for i in lst:
    freq[i]=freq.get(i,0)+1
print(freq)
'''
#merge lists&remove duplicates
'''
l1=[1,2,3]
l2=[3,4,5]

merged=list(set(l1+l2))
print(merged)
'''
#common elements
'''
1=[1,2,3]
l2=[2,3,4]
common=[]
for i in l1:
    if i in l2:
        common.append(i)
print(common)
'''
#remove even number
'''
lst=[1,2,3,4,5]
result=[]
for i in lst:
    if i%2!=0:
        result.append(i)
print(result)
'''
#sum of tuple(no sum)
'''
t=(1,2,3,4)
total=0
for i in t:
    total+=i
print(total)
'''
#list of tuple->diction
'''
lst=[('a',1),('b',2)]
d={}
for key,value in lst:
    d[key]=value
print(d)
'''
#max&min(no max/min)
g=(9,2,5,10)
max_val=min_val=g[0]
for i in g:
    if i>max_val:
       max_val=i
    if i<min_val:
        min_val=i
print("max:",max_val,"min:",min_val)

