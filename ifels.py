#2
# num=int(input("enter a num"))
# if num>0:
#     print("positive")
# elif num <0:
#     print("negative")
# else:
#     print("0")
#3
# year=int(input("enter year"))
# if (year%4==0 and year%100!=0) or (year%400==0):
#     print("leap year")
# else:
#     print("not leap")
#6
# num=int(input("enter a num"))
# if num%2==0:
#     print("even")
# else:
#     print("0dd")
#4
# num1=22
# num2=33
# num3=44
# if num1>num2 and num1>num3:
#     print("largest num1")
# elif num2>num1 and num2>num3:
#     print("num2 larger")
# else:
#     print("num 3 is lrgest")    
#14
# a=int(input())
# b=int(input())
# c=int(input())
# d=(b*b)-(4*a*c)
# if a==0:
#     print("not quadratic")
# else:
#     if d>0:
#         print("roots are real")
#     elif d==0:
#         print("rots are equal")
#     else:
#         print("roots are imaginary")
#8
# a=int(input())
# b=int(input())
# c=int(input()) 
# if a<=0 or b<=0 or c<=0 or (a+b+c<180):
#  print("invalid triangle")
# elif a==b==c:
#  print("equi")
# elif a==b or b==c or c==a:
#  print("isoceles")
# else :
#  print("scalene")
while True:
 line = input() 
 if line == "quit":
    break
 if not line.strip(): 
    continue   
