num = 123
sum = 0

orgnumber = num

while num > 0:
    rem = num % 10
    sum = sum + rem * rem * rem
    num = num // 10


print(sum)

if orgnumber == sum:
    print("given no is armstrong")
else:
    print("given no is not armstrong")


