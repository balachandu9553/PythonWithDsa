num = 153

sum = 0
temp = num
while num > 0:
    digits = temp % 10
    sum = digits ** 3
    temp //= 10

if num == sum:
    print("armstrong")
else:
    print("not amstrong")