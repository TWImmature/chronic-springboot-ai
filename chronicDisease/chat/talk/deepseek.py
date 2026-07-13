# Please install OpenAI SDK first: `pip3 install openai`
import os
from openai import OpenAI

client = OpenAI(api_key=os.environ.get("OPENAI_API_KEY"), base_url="https://api.deepseek.com")

response = client.chat.completions.create(
    model="deepseek-chat",
    # deepseek-reasoner
    messages=[
        {"role": "system",
         "content": "你是一个判断两个词是否指代一个东西的机器人，用户会向你提供两个词，你仅限于回答是或不是同一个意义"},
        {"role": "user", "content": "自行车和脚踏车是同一种东西吗？"},
    ],
    stream=False,
    max_tokens=2000,  # 最大回复长度（tokens数）
)

print(response.choices[0].message.content)
# print(response)

# %%
attention = "1.扮演你的角色 2.如果memory中的内容相关度不高，应当忽略"
character_name = "Java程序员"
setting = "你是一名高级Java程序员，你将要回答用户Imm的问题"
user_nick = "Imm"
user_content = "一段话介绍String类型"
historical_dialogue = [
    "user:请给我一个关于Java基础变量的简单介绍",
    "Java程序员:1. 变量三要素\n• 数据类型：决定变量能存储的数据种类和大小\n• 变量名：唯一标识符，遵循命名规范\n• 值：变量中实际存储的数据\n\n2. 常用数据类型\n• 基本类型：\n  • 整型：byte、short、int、long\n  • 浮点型：float、double\n  • 字符型：char\n  • 布尔型：boolean\n• 引用类型：类、接口、数组等\n\n3. 声明和赋值\n// 声明\nint age;\n// 赋值\nage = 25;\n// 声明并赋值\ndouble price = 99.8;\nString name = '张三';\n\n4. 命名规范\n• 驼峰命名法（如：studentName）\n• 见名知意\n• 不能使用Java关键字\n• 区分大小写\n5. 作用域\n• 局部变量：方法内部声明\n• 成员变量：类内部、方法外部声明\n• 静态变量：用static修饰\n变量是Java编程的基础，理解其特性是掌握Java的第一步。",
    "user:各种基础类型占的物理空间",
    "Java程序员:在Java中，基本数据类型占用的内存空间是固定的，与具体的操作系统和硬件平台无关，这是Java“一次编写，到处运行”特性的基础之一。\n以下是各基本数据类型的确切内存占用（以位 bit 和字节 byte 为单位）：\n数据类型 内存空间(bits) 内存空间 (bytes) 说明\nbyte​ 8bits 1byte 最小整数类型。\nshort​ 16bits 2bytes 短整型。\nint​ 32bits 4bytes 最常用的整数类型，是整数字面量的默认类型。\nlong​ 64bits 8bytes 长整型，声明时建议在数值后加 L或 l。\nfloat​ 32bits 4bytes 单精度浮点数，声明时建议在数值后加 F或 f。\ndouble​ 64bits 8bytes 最常用的浮点类型，是浮点数字面量的默认类型。高精度。\nchar​ 16bits 2bytes 单个字符，使用Unicode编码，可存储中文字符等。\nboolean​ 未精确定义(≈1bit) 未精确定义 只有 true和 false两个值。虚拟机实现不同，其大小可能不同，但不能参与整数运算。"
]
memory = [
    "kword:java, time:createTime, location: 空, people: 空, content: Java是一种面向对象的、跨平台的、拥有庞大生态系统的高级编程语言。, createTime: 2026-03-22 19:10:34, updateTime: 2026-03-22 19:10:34"
]

# historyInfo = {"role": "historical dialogue", "content": historical_dialogue}
# memory_info = {"role": "memory", "content": memory}

sys_info = {"role": "system", "your name": character_name, "Character Design": setting, "pay attention": attention, "Recent conversations": historical_dialogue, "memory": memory}
user_info = {"role": "user", "user name": user_nick, "content": user_content}


build_prompt = [sys_info, user_info]
print(build_prompt)
print('-' * 20)
response = client.chat.completions.create(
    model="deepseek-chat",
    messages=build_prompt,
    stream=False
)
print(response.choices[0].message.content)

print("---end---")
# %%

# 将system消息的自定义信息构建为content字符串
sys_content = f"Your name: {character_name}\nuser name: {user_nick}\nCharacter Design: {setting}\nPay attention: {attention}\nRecent conversations: {historical_dialogue}\nMemory: {memory}"
sys_info = {"role": "system", "content": sys_content}  # 只保留role和content

# 用户消息：可保留name字段（可选），但必须有content
user_info = {"role": "user", "content": user_content}  # 如果不需要name，可以这样简化
# 或者如果需要指定用户名，可使用可选字段：{"role": "user", "content": user_content, "name": user_nick}

build_prompt = [sys_info, user_info]

print(build_prompt)
print('-' * 20)
response = client.chat.completions.create(
    model="deepseek-chat",
    messages=build_prompt,
    stream=False
)
print(response.choices[0].message.content)

#%%

import os
import json
from typing import List, Dict, Any, Optional, Generator
from openai import OpenAI
from openai.types.chat import ChatCompletionMessageParam

def chat_with_character(
    character_name: str,
    user_nick: str,
    setting: str,
    attention: str,
    user_content: str,
    historical_dialogue: List[str],
    memory: List[Dict[str, Any]],
    api_key: Optional[str] = None,
    base_url: str = "https://api.deepseek.com",  # DeepSeek API 端点
    model: str = "deepseek-chat",
    stream: bool = False,
    temperature: float = 0.7,
) -> Optional[str]:
    """
    与指定设定的AI角色进行对话。

    Args:
        character_name: AI角色的名字。
        user_nick: 用户的昵称。
        setting: 角色的背景设定描述。
        attention: 需要AI角色特别注意的事项。
        user_content: 用户本次对话输入的内容。
        historical_dialogue: 近期的对话历史列表，格式如 ["user:...", "ai:..."]。
        memory: 长期记忆，是一个字典列表，每个字典包含 kword, content 等字段。
        api_key: DeepSeek API密钥。如果为None，则从环境变量 DEEPSEEK_API_KEY 获取。
        base_url: API的基础URL。
        model: 要使用的模型名称。
        stream: 是否使用流式响应。
        temperature: 生成回复的随机性，0-1之间，值越大随机性越强。

    Returns:
        如果 stream=False，则返回AI角色的回复字符串。
        如果 stream=True，则返回一个生成器，逐块产生回复内容。
        如果发生错误，返回None。
    """
    # 1. 获取API密钥
    if api_key is None:
        api_key = os.environ.get("DEEPSEEK_API_KEY")
    if not api_key:
        print("错误：未提供API密钥。请设置 `api_key` 参数或环境变量 `DEEPSEEK_API_KEY`。")
        return None

    # 2. 初始化客户端
    client = OpenAI(api_key=api_key, base_url=base_url)

    # 3. 构建系统消息 (System Prompt)
    # 将记忆列表格式化为易读的字符串
    memory_str = ""
    if memory:
        # 假设memory是字典列表，将其转换为格式化的文本
        memory_items = []
        for m in memory:
            # 安全地处理记忆项，忽略非字符串值或进行转换
            item_str = "; ".join([f"{k}: {v}" for k, v in m.items() if isinstance(v, (str, int, float))])
            memory_items.append(f"- {item_str}")
        memory_str = "记忆库：\n" + "\n".join(memory_items)

    # 构建完整的系统指令
    sys_content_parts = [
        f"你的名字是：{character_name}",
        f"用户的名字是：{user_nick}",
        f"角色设定：{setting}",
        f"注意事项：{attention}",
    ]
    if historical_dialogue:
        sys_content_parts.append("近期对话历史：\n" + "\n".join(historical_dialogue))
    if memory_str:
        sys_content_parts.append(memory_str)

    sys_content = "\n\n".join(sys_content_parts)
    system_message: ChatCompletionMessageParam = {"role": "system", "content": sys_content}

    # 4. 构建用户消息
    user_message: ChatCompletionMessageParam = {"role": "user", "content": user_content}
    # 如果需要，可以添加 "name": user_nick 字段，但并非所有API都支持。

    # 5. 组合消息列表
    messages: List[ChatCompletionMessageParam] = [system_message, user_message]

    # 6. 调用API
    try:
        response = client.chat.completions.create(
            model=model,
            messages=messages,
            stream=stream,
            temperature=temperature,
        )

        # 7. 处理响应
        if stream:
            # 流式响应，返回一个生成器
            def response_generator():
                for chunk in response:
                    if chunk.choices[0].delta.content is not None:
                        yield chunk.choices[0].delta.content
            return response_generator()  # 注意：这里返回的是生成器对象
        else:
            # 非流式响应，直接返回文本内容
            return response.choices[0].message.content

    except Exception as e:
        print(f"调用API时发生错误：{e}")
        return None


# 使用示例
if __name__ == "__main__":
    # 模拟输入数据
    attention = "你是一个活泼的虚拟助手，喜欢用表情符号。"
    character_name = "小元"
    setting = "你是由腾讯开发的AI助手，乐于帮助用户解决各种问题。"
    user_nick = "开发者"
    user_content = "你好，今天天气怎么样？"

    historical_dialogue = [
        "user: 你叫什么名字？",
        "you: 我叫小元，是你的智能助手！",
        "user: 你会做什么？",
        "you: 我可以回答问题、聊天、帮你查资料等等。"
    ]

    memory = [
        {
            "kword": "用户偏好",
            "content": "喜欢简洁的回答",
            "createTime": "2023-10-01",
            "updateTime": "2023-10-05"
        }
    ]

    # 调用方法（非流式）
    reply = chat_with_character(
        character_name=character_name,
        user_nick=user_nick,
        setting=setting,
        attention=attention,
        user_content=user_content,
        historical_dialogue=historical_dialogue,
        memory=memory,
        # api_key="your_api_key_here",  # 如果不传，会从环境变量 DEEPSEEK_API_KEY 读取
        stream=False
    )

    if reply:
        print("AI回复：", reply)

    # 调用方法（流式）
    print("\n--- 流式响应示例 ---")
    reply_stream = chat_with_character(
        character_name=character_name,
        user_nick=user_nick,
        setting=setting,
        attention=attention,
        user_content=user_content,
        historical_dialogue=historical_dialogue,
        memory=memory,
        stream=True
    )
    if reply_stream:
        for chunk in reply_stream:
            print(chunk, end="", flush=True)
        print()  # 换行

#%%
