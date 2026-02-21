#builtin functions
#print(),sum(),max(),min(),len(),range(),pow(),type(),dir(),input()
'''print("Hello World")
a=[5,3,4,5,6,7,89]
print(len(a))
for i in range(10):
    print(i,end=" ")
a=[5,3,4,5,6,7,89]
print(type(a))
print(min(a))
print(pow(2,3))
print(dir(a))
s=sum(a)
print(max(a))
print(s)
a=int(input("enter value:"))
print(a)'''


#fromkeys()
'''a="codegnan"
print(a)
print(list(a))
print(set(a))
print(tuple(a))
print(dict(a))#error-single string cannot be converted to a dict directly hence we use fromkeys'''

'''a="Harshini"
b=dict.fromkeys(a)
print(b)
c=dict.fromkeys(a,"angel")
print(c)
c["H"]="hello"
print(c)'''


#Eval()
'''while(1):
    a=int(input("enter a value:"))
    b=int(input("enter b value:"))#accepts only integer values
    print(a+b)'''

'''while(1):
    a=float(input("enter a value:"))
    b=float(input("enter b value:"))#accepts only integer,float values
    print(a+b)'''


'''while(1):
    a=str(input("enter a value:"))
    b=str(input("enter b value:"))#accepts all values,but only concatenates
    print(a+b)'''
'''eval is used to access the user to any type of data'''
'''while(1):
    a=eval(input("enter a value:"))
    b=eval(input("enter b value:"))#accepts all values and does the operation but str must be in "" 
    print(a+b)'''


#enumerate
'''without looping we can print the values by its count of any datatype'''
'''name=["harshini","stephy","sravani","isha","lakshmi","geethika"]
for i in range(len(name)):
    print(i)'''
'''name=["harshini","stephy","sravani","isha","lakshmi","geethika"]
a=dict(enumerate(name))
print(a)
b=dict(enumerate(name,100))
print(b)
b=list(enumerate(name,10))
print(b)
c=b=list(enumerate(name))
print(c)'''

#zip()- we can combine multiple collections into one collection
'''a=[10,20,30,40,50,60]
b=["harshini","stephy","sravani","isha","lakshmi","geethika"]
print(a+b)#merges lists
b1=zip(a,b)
print(b1)#hexadecimal value

c=list(zip(a,b))
print(c)

d=tuple(zip(a,b))
print(d)

e=set(zip(a,b))
print(e)

f=dict(zip(a,b))
print(f)'''
