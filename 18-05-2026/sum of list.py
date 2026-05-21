def sumList(nums):
    sum = 0
    for num in nums:
        sum += num
    return sum

nums = [1,2,3,4]
sum = sumList(nums)
print(sum)