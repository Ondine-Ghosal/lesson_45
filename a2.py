def frequency(s):
    s = s.lower()
    d = {}
    for i in range(len(s)):
        if s[i] in d.keys():
            d[s[i]] += 1

        else:
            d[s[i]] = 1

    return d

def checkAnagram(s1, s2):
    d_s1 = frequency(s1)
    d_s2 = frequency(s2)


    if d_s1 == d_s2:
        print(True)
    else:
        print(False)
inp = input("Enter string1: ")
inp2 = input("Enter string2: ")
checkAnagram(inp, inp2)
