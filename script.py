num = float(input("Enter number 1: "))
num2 = float(input("Enter number 2: "))

while(num2 != 0):
    temp = num2
    num2 = num % num2
    num = temp
gcf = num
print("Gcf of number1 and number 2 is" , gcf)