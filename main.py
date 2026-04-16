# 11
nums = [1,2,3,4,5]
res = []
for x in nums:
    if x % 2 == 1:
        res.append(x)
print(res)

# 12
n = 8
a, b = 0, 1
for _ in range(n):
    print(a)
    a, b = b, a+b

# 13
text = "python"
v = 0
for c in text:
    if c in "aeiou":
        v += 1
print(v)

# 14
nums = [1,2,3]
nums2 = []
for x in nums:
    nums2.append(x*x)
print(nums2)

# 15
n = 5
for i in range(n):
    print("#" * (i+1))

# 16
nums = [10,20,30]
s = 0
for i in range(len(nums)):
    s += nums[i]
print(s)

# 17
text = "level"
ok = True
for i in range(len(text)//2):
    if text[i] != text[-i-1]:
        ok = False
print(ok)

# 18
nums = [4,1,3]
nums.sort()
print(nums)

# 19
for i in range(1,6):
    print(i*i)

# 20
text = "abc"
for c in text:
    print(c.upper())
