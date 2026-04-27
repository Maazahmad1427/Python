# program to take input age and show status of vote
print("check your status of vote")
age = int(input("Enter your age: "))

if age >= 18:
    print("You can vote")
else:
    print("You can't vote")




#input trafic signal color andd find status
print("trafic signals on roads")
light=input("light color: ")
if (light=="green"):
    print("you can go")
elif(light=="yellow"):
    print("wait now and be ready")
elif(light=="red"):
    print("stop")
else: 
    print("light broken")
    




#marks grade calculation
print("find your grade through your numbers")
marks = int(input("Enter marks: "))

if marks >= 85:
    print("Grade A")

elif marks >= 75 and marks < 85:
    print("Grade B")

elif marks >= 60 and marks < 75:
    print("Grade C")

else:
    print("FAILED")
    
    
    
#even or odd number finding
print("find odd and even in digits")
number=int(input("enter your number in digits:"))
rem= number % 2
if rem==0:
    print("even")
else:
    print("odd")
    