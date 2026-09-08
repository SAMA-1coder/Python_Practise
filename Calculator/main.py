
x=0
while x!=6:
 print('Welcome to the calculator:Select the operation you want to perform\n 1.Addition\n 2.Subtraction\n 3.Multiplication\n 4.Divide\n 6.Close')
 x=int(input("Enter choice number: "))
# a=int(input(print("Enter First number: ")))
# b=int(input(print("Enter Second number: ")))

 if x==1:
     a=int(input("Enter First number: "))
     b=int(input("Enter Second number: "))
     sum=a+b
     print('sum is',sum,'\n')
 elif x==2:
     a=int(input("Enter First number: "))
     b=int(input("Enter Second number: "))
     dif=a-b
     print('Difference is',dif,'\n')
 elif x==3:
     a=int(input("Enter First number: "))
     b=int(input("Enter Second number: "))
     mult=a*b
     print('Product is',mult,'\n')
 elif x==4:
     a=int(input("Enter First number: "))
     b=int(input("Enter Second number: "))
     div=a/b
     print('Division is',div,'\n')
 elif x==6:
     print('Goodbye!!')
 else:
     print('Enter valid number')
