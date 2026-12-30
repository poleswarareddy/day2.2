#8.Triangle validity + type (equi/iso/scalene)
# a=int(input())
# b=int(input())
# c=int(input()) 
# if a<=0 or b<=0 or c<=0 or (a+b+c<180):
#   print("invalid triangle")
# elif a==b==c:
#   print("equi")
# elif a==b or b==c or c==a:
#   print("isoceles")
# else :
#  print("scalene")
 #11.ticket price accorng to ages
# age=int(input())
# if age<5:
#  print("ticket price=free")
# elif age<=12:
#  print("ticket price=50")
# elif age<=18:
#  print("ticket price=100")
# elif age<=59:
#  print("ticket price=150")
# else:
#  print("tickep=80")
#while
#Sum of digits of an integer
# n=int(input())
# total=0
# while (n>0):
#     digit=n%10
#     total=total+digit
#     n=n//10
# print(total)
#reverse of digits
# n=int(input())
# res=0
# while (n>0):
#     res=res*10+n%10
#     n=n//10
# print(res)
#Count digits in a number
# n=int(input())
# count=0
# while n>0:
#     n=n//10
#     count+=1
# print(count)
#Check palindrome number(no string)
# n=int(input())
# res=0
# temp=n
# while (n>0):
#     res=res*10+n%10
#     n=n//10
# if res==temp:
#     print("palindrome")
# else:
#     print("not a palindrome")
#GCD via Euclid's algorithm
# n=int(input())
# m=int(input())
# while m!=0:
#     n,m=m,n%m
# print(n)
#Collatz sequence length
# n=int(input())
# length=1
# while n>1:
#     if n%2==0:
#         n=n/2
#     else:
#         n=3*n+1
#     length+=1
# print(length)
#Binary representation of a number
n=int(input())
ch=""
while n>0:
    res=n%2
    ch=str(res)+ch
    n=n//2
print(ch)

    