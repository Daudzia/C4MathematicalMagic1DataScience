num = int(input("Enter any number"))
digits = len(str(num))
resultnumber = 0
temp = num
while temp > 0:
    digit = temp % 10
    resultnumber+= digit ** digits
    temp = temp//10
if resultnumber == num:
    print("Armstrong number")
else:
    print("not")