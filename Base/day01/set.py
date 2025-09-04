# ==========================
# 集合示例
# ==========================
print("=== 集合示例 ===")

# 定义集合
s1 = {1, 2, 3}
s2 = set([2, 3, 4, 4])
print("s1:", s1)   # {1, 2, 3}
print("s2:", s2)   # {2, 3, 4} 自动去重

# 空集合
s_empty = set()
print("空集合:", s_empty)

# 添加元素
s1.add(4)
print("s1 add 4:", s1)
s1.update([5, 6])
print("s1 update [5,6]:", s1)

# 删除元素
s1.remove(2)  # 存在才删除，否则报错
print("s1 remove 2:", s1)
s1.discard(10)  # 不存在也不会报错
print("s1 discard 10:", s1)
popped = s1.pop()  # 随机删除一个元素
print("s1 pop():", popped, "s1 now:", s1)
s1.clear()  # 清空集合
print("s1 clear():", s1)

# 判断元素是否在集合中
s = {1, 2, 3}
print("3 in s?", 3 in s)
print("4 not in s?", 4 not in s)

# 集合运算
s1 = {1, 2, 3}
s2 = {2, 3, 4}
print("s1 | s2 (并集):", s1 | s2)
print("s1 & s2 (交集):", s1 & s2)
print("s1 - s2 (差集):", s1 - s2)
print("s1 ^ s2 (对称差集):", s1 ^ s2)

# 子集和超集
s3 = {1,2}
print("s3 <= s1?", s3 <= s1)  # 子集
print("s1 >= s3?", s1 >= s3)  # 超集

# 遍历集合
print("遍历 s2:")
for elem in s2:
    print(elem, end=" ")
print()
