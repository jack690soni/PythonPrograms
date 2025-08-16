#Roman number reading program

# IV=4
I=1
V=5
X=10
L=50
C=100
D=500
M=1000
print("Program To Convert Roman Number to Decimal")
roman=input("Enter Roman Number :")
output=0
num2=0

for sym in (roman[::-1]):
    if(sym=="I"):
        num1=1
    elif(sym=="V"):
        num1=5
    elif(sym=="X"):
        num1=10
    elif(sym=="L"):
        num1=50
    elif(sym=="C"):
        num1=100
    elif(sym=="D"):
        num1=500
    elif(sym=="M"):
        num1=1000
    else:
        print("Invalid Input")
    
    
    
    if(num1<num2):
        output=output-num1
        
    else:
        output=output+num1    
    num2=num1
print(output)
