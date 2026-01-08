num = int(input("Enter a number: "))
temp = num
power = len(str(num))
result = 0

while temp > 0:
    digit = temp % 10
    result += digit ** power
    temp //= 10

if result == num:
    print(num, "is an Armstrong Number")
else:
    print(num, "is not an Armstrong Number")
