def print_factors(number):
    for i in range (1,number +1):
        if number % i == 0:
            print(i)
num = int(input("What number would u like to find the factors of?: "))
print_factors(num)