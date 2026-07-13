from langchain.tools import tool
from langchain.agents import create_agent
from dotenv import load_dotenv

@tool
def test(text: str) -> str:
    return f"{text}"



# 健康记录时的一次对话
def get_health_record_chat(json_data):
    # 获取数据
    setting = json_data.get('setting', '')
    user_content = json_data.get('user_content', '')
    dialogues_json = json_data['historical_dialogue']
    themes_json = json_data.get['themes']
    # 创建智能体
    agent = create_agent(
        "deepseek-chat",
        tools=[test]
    )
    # 提示词设置
    messages = [
        {"role": "system", "content": f"{setting}"},
        {"role": "user", "content": f"以下为用户已有的历史聊天内容主题，使用主题搜索工具时请使用以下主题进行搜索：{themes_json}"},
    ]
    len_temp = len(dialogues_json)
    for i in range(len_temp):
        json_temp = dialogues_json[len_temp-i-1]
        messages.append({"role": "user", "content": f"{json_temp.get('question', '')}"})
        messages.append({"role": "assistant", "content": f"{json_temp.get('answer', '')}"})
    messages.append({"role": "user", "content": f"{user_content}"})
    print("---health test---")
    print( messages)
    print("---health test---")
    # 调用智能体
    # response = agent.invoke({
    #     "messages": messages
    # })