# ==========================
# Python 函数示例
# ==========================
print("=== 函数定义与调用 ===")

# 1. 基本函数
def greet(name):
    """打印问候语"""
    print(f"Hello, {name}!")

greet("Alice")

# 2. 有返回值的函数
def add(a, b):
    return a + b

result = add(2, 3)
print("add(2,3):", result)

# 3. 参数类型示例
# 位置参数
def func_pos(a, b):
    print("位置参数:", a, b)
func_pos(1,2)

# 默认参数
def func_default(a, b=10):
    print("默认参数:", a, b)
func_default(5)
func_default(5, 20)

# 关键字参数
def func_keyword(a, b):
    print("关键字参数:", a, b)
func_keyword(b=2, a=1)

# 可变参数 *args 和 **kwargs
def func_var(*args, **kwargs):
    print("args:", args)
    print("kwargs:", kwargs)

func_var(1,2,3, x=10, y=20)

# 4. 嵌套函数与返回函数
def outer(x):
    def inner(y):
        return x + y
    return inner

f = outer(10)
print("outer(10)返回函数f，f(5):", f(5))

# 5. 匿名函数 lambda
add_lambda = lambda a,b: a+b
print("lambda add(2,3):", add_lambda(2,3))

lst = [(1,2), (3,1), (5,0)]
lst.sort(key=lambda x: x[1])
print("按第二个元素排序:", lst)

# 6. 文档字符串
def doc_example():
    """这是一个示例函数，用于展示docstring"""
    pass

help(doc_example)

# 7. 函数作用域
x = 10

def func_scope():
    global x
    x = 20  # 修改全局变量
func_scope()
print("修改全局变量x:", x)


def calc(a, b):
    return a+b, a-b, a*b, a/b

s, diff, prod, quot = calc(10, 5)
print("和:", s)
print("差:", diff)
print("积:", prod)
print("商:", quot)
