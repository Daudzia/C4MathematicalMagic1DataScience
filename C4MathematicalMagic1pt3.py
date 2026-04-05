def romantoint(roman):
    roman1 = {'M': 1000, 'D': 500, 'C': 100, 'L': 50, 'X': 10, 'V': 5, 'I': 1}
    result=0
    for i in range (0, len(roman)-1):
        if roman1[roman[i]] < roman1[roman[i+1]]:
            result -= roman1[roman[i]]
        else:
            result += roman1[roman[i]]
    return result + roman1[roman[-1]]
roman = str(input("Enter roman numeral")) 
print(romantoint(roman))