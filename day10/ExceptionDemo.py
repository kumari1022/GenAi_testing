try:
    #age=int(input("Enter Age:"))
    #print("Student Age is : ",age)
    a=int(input("enter a number"))
    b=int(input("Enter a number"))
    c=a/b
    print("result:",c)
except ValueError as e:
    print("invalid value",e)
except ZeroDivisionError as e:
    print("zero division exception",e)
else:
    print("Result:",c)
finally:
    print("i'll always do my job")
#sample data
#TC1:20,Tc2:Ten