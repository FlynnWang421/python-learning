# 一个简单的四则运算计算器

# 1. 让用户输入第一个数字
num1 = float(input("请输入第一个数字： "))

# 2. 让用户输入运算符
op = input("请输入运算符 (+, -, *, /)： ")

# 3. 让用户输入第二个数字
num2 = float(input("请输入第二个数字： "))

# 4. 根据运算符做不同的运算
if op == "+":
    result = num1 + num2
elif op == "-":
    result = num1 - num2
elif op == "*":
    result = num1 * num2
elif op == "/":
    if num2 == 0:
        print("错误：除数不能为 0")
        result = None
    else:
        result = num1 / num2
else:
    print("错误：不支持的运算符")
    result = None

# 5. 如果 result 有值，就打印结果
if result is not None:
    print(f"结果：{num1} {op} {num2} = {result}")
