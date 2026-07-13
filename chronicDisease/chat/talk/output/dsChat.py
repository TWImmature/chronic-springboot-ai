import os
from openai import OpenAI
import json

CHATBASEURL = "https://api.deepseek.com"  # DeepSeek API地址
MODELC = "deepseek-chat"  # 普通对话模型
MODELR = "deepseek-reasoner"  # 推理模型
MODE_V4_FLASH = "deepseek-v4-flash"
MODE_V4_PRO = "deepseek-v4-pro"

# 基础标准对话
def get_standard_chat(json_data):
    """
    输入{"system_context": ???, "example_context": ???, "recent_context": ???, "user_context": ???}
    输出AI的回复内容
    :param json_data: 输入的json
    :return: str AI模型生成的回复内容。
    """
    system_context = json_data["system_context"]
    contents = []
    example_context = json_data["example_context"]
    tool_context = json_data["tool_context"]
    recent_context = json_data["recent_context"]
    user_context = json_data["user_context"]
    contents.append(example_context)
    contents.append(tool_context)
    contents.append(recent_context)
    client = OpenAI(
        api_key=os.environ.get("OPENAI_API_KEY"),
        base_url=CHATBASEURL
    )

    messages = [{"role": "system", "content": system_context}]
    for content in contents:
        if content:
            messages.append({"role": "user", "content": content})
    messages.append({"role": "user", "content": user_context})
    print("--- standard_chat ---")
    # print(messages)
    for i in range(len(messages)):
        print(messages[i]["content"])

    answer = client.chat.completions.create(
        model=MODELR,
        messages=messages,
        stream=False,
        max_tokens=10000
    ).choices[0].message.content
    print(answer)
    print("--- standard_chat ---")
    return answer

# 对话
def generate_character_response(attention, character_name, setting, user_nick, user_content, historical_dialogue,
                                memory):
    """
    根据给定的角色设定、记忆和对话历史，调用大语言模型生成符合角色的回复。

    参数:
        attention (str): 需要AI角色特别注意的指令或事项。
        character_name (str): AI角色的名称。
        setting (str): AI角色的背景设定、性格描述等。
        user_nick (str): 用户的昵称。
        user_content (str): 用户当前轮次输入的对话内容。
        historical_dialogue (list): 近期的对话历史列表，格式通常为 ["user: ...", "you: ..."]。
        memory (list): 角色的长期记忆列表，每个记忆项为一个格式化的字符串。

    返回:
        str: AI模型生成的回复内容。
    """

    # 初始化客户端
    # base_url DeepSeek
    client = OpenAI(
        api_key=os.environ.get("OPENAI_API_KEY"),
        base_url=CHATBASEURL  # 请确认这是正确的DeepSeek API地址
    )

    # 构建系统消息内容
    sys_content = f"""你的名字: {character_name}
用户名字: {user_nick}
角色设计: {setting}
特别注意: {attention+"。一步一步思考。"}
近期对话记录: {historical_dialogue}
记忆库: {memory}"""

    # 构建消息列表
    sys_info = {"role": "system", "content": sys_content}
    user_info = {"role": "user", "content": user_content}
    print("---test chat---")
    print(sys_content)
    print(user_info)
    print("---test chat---")

    messages = [sys_info, user_info]

    # 调用API获取回复
    response = client.chat.completions.create(
        model=MODELR,  # 指定使用的模型
        messages=messages,
        stream=False,  # 非流式输出
        max_tokens=10000  # 最大回复长度（tokens数）
    )

    # 返回模型的回复文本
    return response.choices[0].message.content

# 提取关键词
def get_keywords(text):
    client = OpenAI(
        api_key=os.environ.get("OPENAI_API_KEY"),
        base_url=CHATBASEURL
    )
    sys_content1 = """任务：用户将输入一段多轮对话的文本，请从对话中分析最新的关键词，输出1至4个中文字符即可，此关键词尽量为一个无修饰的名词，最好是一个类别或一个实物。一步一步思考。
注意：最新的，最新的，最新的
输出模板: {"keyword": "???"}
"""

    sys_content2 = f"""示例输入1：[
  {{
    "speaker": "user",
    "text": "下班了？今天还挺早。"
  }},
  {{
    "speaker": "assistant",
    "text": "嗯，活儿干完了。你吃饭没？"
  }},
  {{
    "speaker": "user",
    "text": "没呢，正想约你一起去吃面。"
  }}
],
示例输出1：{{"keyword": "面条"}},
示例输入2：[
  {{
    "speaker": "user",
    "text": "嘿，问你个奇怪的问题。如果你能瞬间去地球上的任何一个角落，但只能停留一分钟，你会去哪？"
  }},
  {{
    "speaker": "assistant",
    "text": "这个有意思……我可能会选挪威的斯瓦尔巴全球种子库。想去看看那扇‘末日大门’后面到底是什么样。你呢？"
  }},
  {{
    "speaker": "user",
    "text": "哇，这么硬核。我可能会选……马里亚纳海沟最深处，想亲眼看看人类到过的最低点。"
  }},
  {{
    "speaker": "assistant",
    "text": "厉害，那压力得多大。不过一分钟，估计只来得及感受一下绝对的黑暗和寂静。"
  }},
  {{
    "speaker": "user",
    "text": "对啊，就是图个“我到过”的感觉。那换个设定，如果这个超能力可以带一件小东西回来做纪念呢？"
  }},
  {{
    "speaker": "assistant",
    "text": "那我得从种子库带颗种子出来？不过好像违反国际公约了……也许就捡块南极冰盖下的纯黑色石头吧。"
  }},
  {{
    "speaker": "user",
    "text": "酷。那我得想办法从海沟捞点沉积物，说不定有未知微生物，能发篇论文。"
  }},
  {{
    "speaker": "assistant",
    "text": "哈哈，瞬间从旅行家变科学家。不过说真的，这种‘一分钟奇迹’更像是一种终极的孤独体验吧，看到了也无法分享。"
  }},
  {{
    "speaker": "user",
    "text": "没错，就像做了一个只有自己知道的、无比真实的梦。……话说，我们是不是想得太认真了？"
  }}
]
示例输出2：{{"keyword": "想象"}}
示例输入3：[
  {{
    "speaker": "user",
    "text": "我现在大四没有课了"
  }},
  {{
    "speaker": "assistant",
    "text": "我还以为你还有课呢,就差毕设了吧。"
  }},
  {{
    "speaker": "user",
    "text": "谁大四下还有课啊，是的，好像还有实习，但是没有通知什么时候。"
  }},
  {{
    "speaker": "assistant",
    "text": "学校的还是自己找的实习？"
  }},
    {{
    "speaker": "user",
    "text": "学校的。"
  }},
]
示例输出3：{{"keyword": "实习"}}
"""

    messages = [{"role": "system", "content": sys_content1+sys_content2}, {"role": "user", "content": text}]
    print("---test word---")
    print(sys_content1+sys_content2)
    print(text)
    print("---test word---")
    response = client.chat.completions.create(
        model=MODELC,
        messages=messages,
        stream=False,
        max_tokens=3000
    )
    print("---test word---")
    print(response.choices[0].message.content)
    print("---test word---")
    return response.choices[0].message.content


#  提取信息
def get_infor_chat(json_data):
    user_name = json_data.get('user_name', '')
    assistant_name = json_data.get('assistant_name', '')
    system_time = json_data.get('system_time', '')
    dialogues = json_data.get('dialogues', [])
    client = OpenAI(
        api_key=os.environ.get("OPENAI_API_KEY"),
        base_url=CHATBASEURL  # DeepSeek API地址
    )
    sys_content = f"""任务：用户将输入一段多轮对话的文本，请从中分析出规则化的信息，并返回一个下述输出格式的字符串。
警告：请勿返回任何多余的文本，请勿返回任何多余的文本，请勿返回任何多余的文本。一步一步思考。信息应为user提出、认可、默认的信息，若仅是assistant提出，则不提取此信息，更倾向于发生的事实。避免重复信息。
输入格式：{{'user_name': '???', 'assistant_name': '???', 'system_time': '???', 'dialogues': ['create_time: ???, user: ???, assistant: ???', 'create_time: ???, user: ???, assistant: ???', ...]}}
输出格式：[{{\"time\": \"???\", \"location\": \"???\", \"people\": \"???\", \"content\": \"???\", \"keyword\": \"???\"}}, {{\"time\": \"???\", \"location\": \"???\", \"people\": \"???\", \"content\": \"???\", \"keyword\": \"???\"}}, ...]
格式注意： ??? 表示任意字符串， ... 表示任意数量，其他内容请严格保持。输入格式以单引号为主，输出格式以双引号为主。system_time是当前系统时间。create_time是对话时系统时间。time时间刻，判断应该以对话内容为主，系统时间为辅助，可具体可相对。location信息地点，在正确前提下具体，可空。people参与人物，英文逗号分割，在正确前提下全面，可空。content完整信息表述，在简洁前提下准确，非空。keywrod关键字，尽量为常用词语而不是造词，一至五个中文字符，做为信息的标志，关键词可重复。
输入示例：{{'user_name': '用户', 'assistant_name': '助手',  'now_time': '2026-03-25T16:33:33',  'dialogues': [ 'create_time: 2026-03-25T16:01:13, user: 你好，今天天气怎么样？, assistant: 你好，今天天气晴朗，气温20度。', 'create_time: 2026-03-25T16:05:13, user: 谢谢。我计划去公园，你觉得呢？, assistant: 去公园是个好主意，适合户外活动。', 'create_time: 2026-03-25T16:01:13, user: 你有什么推荐的活动吗？, assistant: 你可以带一些零食，和朋友一起野餐。', 'create_time: 2026-03-25T16:10:13, user: 好建议。我朋友喜欢打羽毛球。, assistant: 那可以带上羽毛球拍，公园里通常有场地。', 'create_time: 2026-03-25T16:01:13, user: 对了，明天会下雨吗？, assistant: 根据预报，明天多云，但不会下雨。', 'create_time: 2026-03-25T16:14:10, user: 太好了。我周末想去爬山。, assistant: 爬山不错，但记得穿合适的鞋子。', 'create_time: 2026-03-25T16:21:22, user: 是的。你知道附近有什么山吗？, assistant: 附近有西山，风景很好，而且不太陡。', 'create_time: 2026-03-25T16:29:50, user: 谢谢。我需要准备什么？, assistant: 准备水、食物、防晒霜，还有地图。', 'user: 地图？可以用手机吗？, assistant: 当然，手机导航很方便，但确保电量充足。', 'create_time: 2026-03-25T16:33:33, user: 好的，非常感谢你的帮助！, assistant: 不客气，祝你玩得愉快！']}}
输出示例：[{{\"time\": \"2026-03-25\", \"location\": \"当地\", \"people\": \"nick\", \"content\": \"天气晴朗，气温20度。\", \"keyword\": \"天气\"}}, {{\"time\": \"2026-03-25T06:01:04\", \"location\": \"公园\", \"people\": \"nick\", \"content\": \"nick计划去公园\", \"keyword\": \"公园\"}}, {{\"time\": \"2026-03-25T06:10:13\", \"location\": \"公园\", \"people\": \"nick\", \"content\": \"用户认为带零食和朋友一起去公园野餐是好主意\", \"keyword\": \"???\"}},{{\"time\": \"create_time: 2026-03-25T06:10:13\", \"location\": \"喜好\", \"people\": \"朋友\", \"content\": \"nick的朋友喜欢打羽毛球\", \"keyword\": \"喜好\"}}, {{\"time\": \"明天\", \"location\": \"当地\", \"people\": \"nick\", \"content\": \"明天多云，但不会下雨。\", \"keyword\": \"天气\"}}, {{\"time\": \"2026-03-25T06:21:22\", \"location\": \"西山\", \"people\": \"nick\", \"content\": \"nick附件有西山\", \"keyword\": \"山\"}}, {{\"time\": \"2026-03-25T06:29:50\", \"location\": \"西山\", \"people\": \"nick\", \"content\": \"nick认可西山风景很好\", \"keyword\": \"风景\"}}, {{\"time\": \"2026-03-25T06:40:51\", \"location\": \"西山\", \"people\": \"nick\", \"content\": \"nick认可爬山准备水、食物、防晒霜，手机\", \"keyword\": \"爬山\"}}]
示例注意：对于描述user和assistant长期有效的个人信息，如喜好，名字，生日，身高体重年龄（各类常用指标），由用户提出或得到了用户的认可，记录并设keyword为'个人信息'，描述其他人物的信息则不在此特例。对于keyword的内容，如天气晴朗则使用'天气'而不是'天气晴朗'，计划去公园则使用'公园'而不是'计划去公园'，非user或assistant的爱好使用'爱好'不是'喜欢打羽毛球'，keyword应该尽可能为名词而去掉状态形容，此名词应该概述一个类别或指定一个实物，避免为一个动作。对于地点不明显特例信息，如"nick的朋友喜欢打羽毛球"，无具体地址但有喜好和羽毛球两个关键，喜好中有羽毛球，可将喜好设为location，被包含的羽毛球设为keyword，但不要强行这样，location可为空，keyword绝对不为空。对于是否记录为信息，用户默认"天气晴朗，气温20度。"则记录，用户提出"计划去公园"-记录，用户认可"带零食和朋友一起去公园野餐是好主意"-记录，若用户不认可则内容为"nick不认可..."-记录，用户未回应"穿合适的鞋子"-不记录。对于信息拆分，"nick附件有西山"和"nick认可西山风景很好"，可独立，都记录。对于信息重复，最后三轮都是爬山准备什么，一个信息可以说明则避免无意义重复。
"""
    user_content = f"{{'user_name': {user_name}, 'assistant_name': {assistant_name}, 'system_time': {system_time}, 'dialogues': {dialogues}}}"

    messages = [{"role": "system", "content": sys_content}, {"role": "user", "content": user_content}]
    print("---test infor---")
    print(sys_content)
    print(user_content)
    print("---test infor---")
    response = client.chat.completions.create(
        model=MODELR,  # 模型名称
        messages=messages,
        stream=False,  # 非流式输出
        max_tokens=10000  # 最大回复长度（tokens数）
    )
    print(response.choices[0].message.content)
    print("---test---")
    return response.choices[0].message.content



