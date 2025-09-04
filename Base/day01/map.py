# ==========================
# 字典示例
# ==========================
print("=== 字典示例 ===")

# 1. 定义字典
d1 = {"name": "Alice", "age": 25, "city": "New York"}
d2 = dict(name="Bob", age=30)
d_empty = {}
print("d1:", d1)
print("d2:", d2)
print("空字典:", d_empty)

# 2. 访问元素
print("访问name:", d1["name"])          # Alice
print("访问age:", d1.get("age"))        # 25
print("访问job（默认值）:", d1.get("job", "Unknown"))  # Unknown

# 3. 修改和添加元素
d1["age"] = 26
d1["job"] = "Engineer"
print("修改和添加后:", d1)

# 4. 删除元素
d1.pop("city")     # 删除指定key
print("pop city:", d1)
d1.popitem()       # 删除最后插入的键值对
print("popitem:", d1)
del d1["name"]     # 删除指定key
print("del name:", d1)
d1.clear()         # 清空字典
print("clear:", d1)

# 5. 遍历字典
d = {"a": 1, "b": 2, "c": 3}
print("遍历key:")
for key in d:
    print(key, end=" ")
print("\n遍历value:")
for value in d.values():
    print(value, end=" ")
print("\n遍历key-value:")
for key, value in d.items():
    print(key, value)

# 6. 字典常用方法示例
d = {"x": 10, "y": 20}
print("keys():", d.keys())
print("values():", d.values())
print("items():", d.items())
print("get('z',0):", d.get("z", 0))
d.update({"z": 30})
print("update添加z:", d)
print("pop('x'):", d.pop("x"))
print("popitem():", d.popitem())
d.clear()
print("clear():", d)

nums=[1,2,3,4]
m=map(lambda x:x**2,nums)
print(m)