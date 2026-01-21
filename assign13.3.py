
num = int(input("Enter a number: "))

sum_of_factors = 0

for i in range(1, num):
    if num % i == 0:
        sum_of_factors = sum_of_factors + i

if sum_of_factors == num:
    print("It is a perfect number!")
else:
    print("It is not a perfect number.")