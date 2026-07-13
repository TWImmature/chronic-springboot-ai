# 将文件 i.txt 中的所有双引号替换为单引号
def replace_quotes_in_file():
    # 读取原文件内容
    with open('i.txt', 'r', encoding='utf-8') as file:
        content = file.read()

    # 将双引号替换为单引号
    new_content = content.replace('"', "'")

    # 将修改后的内容写回原文件（覆盖）
    with open('i.txt', 'w', encoding='utf-8') as file:
        file.write(new_content)

    print("替换完成！文件 i.txt 中的所有双引号已改为单引号。")


# 执行函数
if 1:
    replace_quotes_in_file()