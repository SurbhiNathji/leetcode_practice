#You are given an array of integers nums and an integer target,
# return indices of the two numbers such that they add up to target.


nums = [3,3]
target = 6

for i in range(len(nums)):
    if (target - nums[i] in nums) and (i != nums.index(target-nums[i])):
        print("[",i,nums.index(target-nums[i]),"]")
        break
    else:
        continue