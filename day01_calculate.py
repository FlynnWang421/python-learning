# day01_calculate.py
# 一个支持循环的四则运算 + 幂运算 计算器

while True:
    # 1. 让用户输入第一个数字
    num1 = float(input("请输入第一个数字： "))

    # 2. 让用户输入运算符
    op = input("请输入运算符 (+, -, *, /, ^)： ")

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
    elif op == "^":
        # 幂运算：num1 的 num2 次方
        result = num1 ** num2
    else:
        print("错误：不支持的运算符")
        result = None

    # 5. 如果 result 有值，就打印结果
    if result is not None:
        print(f"结果：{num1} {op} {num2} = {result}")

    # 6. 询问是否继续
    choice = input("是否继续计算？(y/n)： ")
    if choice.lower() != "y":
        print("计算器已退出，再见！")
        break
