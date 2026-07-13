def escape_braces_in_file(input_file, output_file):
    """
    读取输入文件，将每个 { 替换为 {{，每个 } 替换为 }}，然后写入输出文件
    """
    try:
        # 读取原文件内容
        with open(input_file, 'r', encoding='utf-8') as f:
            content = f.read()

        # 替换大括号
        # 将 { 替换为 {{，将 } 替换为 }}
        escaped_content = content.replace('{', '{{').replace('}', '}}')

        # 写入新文件
        with open(output_file, 'w', encoding='utf-8') as f:
            f.write(escaped_content)

        print(f"转换完成！已保存到: {output_file}")
        print(f"原文件字符数: {len(content)}")
        print(f"新文件字符数: {len(escaped_content)}")

    except FileNotFoundError:
        print(f"错误: 找不到文件 {input_file}")
    except Exception as e:
        print(f"处理文件时出错: {e}")


# 使用示例
if 1:
    input_path = "TXT/d.txt"
    output_path = "TXT/d1.txt"

    # 执行转换
    escape_braces_in_file(input_path, output_path)
    print("---end---")