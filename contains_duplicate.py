# https://leetcode.com/problems/contains-duplicate/

#Given an integer array nums, return true if any value appears at least twice in the array,
# and return false if every element is distinct.

nums=[1,2,3,1]
result=0
saved = set()

for i in nums:
    if i in saved:
        print("true")
    saved.add(i)
print("false")