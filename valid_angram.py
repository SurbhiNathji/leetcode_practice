#Given two strings s and t, return true if t is an anagram of s, and false otherwise.

s = "aacc"
t = "ccc"
check=0

s_characters = list()
t_characters = list()

if len(s)==len(t):
    for i in s:
        s_characters.append(i)
    for i in t:
        t_characters.append(i)
        if i in s_characters:
            check +=1
            s_characters.remove(i)
    if check == len(s) and len(t) == len(t):
        print("true")
    else:
        print("false")
else:
    print("false")


