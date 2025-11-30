name="codingal"
age=15
is_student=True
weight=38.5

print("Name :",name)
print("Data type of name variable" ,type(name))
print("age :",age)
print("Data type of age variable" ,type(age))
print("is_student :",is_student)
print("Data type of is_student variable" ,type(is_student))
print("weight :" ,weight)
print("Data type of weight variable" ,type(weight))
print("after type casting")
age=str(age)
print("Data type of age variable" ,type(age))
is_student=str(is_student)
print("Datatype of is_student variable" ,type(is_student))
weight=int(weight)
print("Data type of weight variable" ,type(weight))

#activity 02
num1=10
num2=38
print("Addition",num1+num2)
print("Subtraction",num1-num2)
print("Multiplication",num1*num2)
print("Division",num1/num2)
print("Modulus",num1%num2)
print("Exponent",num1**4)
print("Floor Division",num1//num2)
result= num1/num2**2+10
print("The result is" ,result)

#activity 03
firstname="codingal"
lastname="educations"
fullname=firstname+" "+lastname
print(fullname)
print("firstname" ,firstname)
print("lastname" ,lastname)
print("fullname" ,fullname)

word="education"
print("the length of word is" ,len(word))
print("first letter of word is" ,word[0])
print("last letter of word is" ,word[-1])
print("word slice" ,word[1:4])

#activity 04
x=input("Enter your number")
y=input("Enter your number")
temp=x
x=y
y=temp

print("The value of x after swapping" ,x)
print("The value of y after swapping" ,y)