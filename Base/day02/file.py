import os

input_file = "input.txt"
output_file = "output.txt"

# 如果输入文件不存在，先创建一个示例文件
if not os.path.exists(input_file):
    with open(input_file, "w") as f:
        f.write("Alice,25\n")
        f.write("Bob,30\n")
        f.write("Charlie,22\n")
        f.write("David,28\n")

try:
    # 打开文件读取数据
    with open(input_file, "r") as f:
        lines = f.readlines()  # 读取所有行到列表

    processed_lines = []
    for line in lines:
        line = line.strip()  # 去掉换行符
        if not line:
            continue  # 跳过空行
        name, age_str = line.split(",")
        age = int(age_str)

        # 处理逻辑：年龄大于25的人加标记
        if age > 25:
            processed_line = f"{name} ({age}) - Senior"
        else:
            processed_line = f"{name} ({age}) - Junior"

        processed_lines.append(processed_line)

    # 写入新文件
    with open(output_file, "w") as f:
        for pline in processed_lines:
            f.write(pline + "\n")

    print(f"处理完成，结果写入 {output_file}")

except FileNotFoundError:
    print(f"文件 {input_file} 不存在！")
except ValueError as ve:
    print("数据格式错误:", ve)
except Exception as e:
    print("发生其他错误:", e)
