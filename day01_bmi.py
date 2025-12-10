# day01_bmi.py
# 计算 BMI 并给出简单体型评价

height = float(input("请输入身高（米）： "))
weight = float(input("请输入体重（公斤）： "))

bmi = weight / (height ** 2)

print(f"你的 BMI 为：{bmi:.2f}")

if bmi < 18.5:
    print("体型：偏瘦")
elif bmi < 24:
    print("体型：正常")
elif bmi < 28:
    print("体型：偏重")
else:
    print("体型：肥胖")
