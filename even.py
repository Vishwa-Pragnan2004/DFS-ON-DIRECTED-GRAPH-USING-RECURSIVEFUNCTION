# x  = [6,1,3,7,8,9,5]

# z= set(x)
# p = []
# for i in z:
#     if(i%2==0):
#         p.append(i)
# for j in z:
#     if(j%2!=0):
#         p.append(j)
# #w = i+j

str1=input()
arrayStr=list(map(int, str(str1)))
even=[]
odd=[]
list1=[]
def fd(arrayStr):
    for i in arrayStr:
        i=int(i)
        if i%2==0:
         even.append(i)
        else:
           odd.append(i)
        list1=even.extend(odd)    
    print(arrayStr)

fd(arrayStr)
print(list1)
