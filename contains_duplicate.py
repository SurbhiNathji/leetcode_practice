# https://leetcode.com/problems/contains-duplicate/

nums=[1,2,3,1]
result=0
saved = set()

for i in nums:
    if i in saved:
        print("true")
    saved.add(i)
print("false")