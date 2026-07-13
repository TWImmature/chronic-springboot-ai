from flask import Flask, request, jsonify
import base64
from chat.talk.output.dsChat import *
from kword.vector.wordVector import *

app = Flask(__name__)


# test -------------------------------------------------------------------------------------------
@app.route('/api/data', methods=['GET'])
def get_data():
    data = {
        'code': 1,
        "msg": "success",
        "data": "Hello, World!"
    }
    return jsonify(data)


@app.route('/api/data', methods=['POST'])
def post_data():
    data = request.get_json()
    test_str = f"{data}"
    print(test_str)
    return jsonify({
        "code": 1,
        "msg": "success",
        "data": data
    }), 201


# chat -------------------------------------------------------------------------------------------

# 一轮对话
@app.route('/chat/talk', methods=['POST'])
def talk():
    """
    处理聊天请求的端点。
    期望的JSON格式见下方示例。
    """
    try:
        data = request.get_json()
        # 从JSON数据中提取各个字段
        attention = data.get('attention', '')
        character_name = data.get('character_name', '')
        setting = data.get('setting', '')
        user_nick = data.get('user_nick', '')
        user_content = data.get('user_content', '')
        historical_dialogue = data.get('historical_dialogue', [])
        memory = data.get('memory', [])

        # 调用生成函数
        reply = generate_character_response(
            attention, character_name, setting, user_nick,
            user_content, historical_dialogue, memory
        )

        # 返回生成的回复
        return jsonify({
            "code": 1,
            "msg": "success",
            "data": reply
        })
    except Exception as e:
        return jsonify({
            "code": 0,
            "msg": "error",
            "data": f"处理请求时出错：{str(e)}",
        }), 400

# 获取对话关键词
@app.route('/chat/key', methods=['POST'])
def get_key():
    try:
        data = request.get_json()
        text = data.get('text', '')
        print(text)
        print("---text---")
        reply = get_keywords(text)
        return jsonify({
            "code": 1,
            "msg": "success",
            "data": reply
        })
    except Exception as e:
        return jsonify({
            "code": 0,
            "msg": "error",
            "data": f"处理请求时出错：{str(e)}",
        }), 400

#  提取信息
@app.route('/chat/infor', methods=['POST'])
def get_infor():
    try:
        json_data = request.get_json()
        reply = get_infor_chat(json_data)
        return jsonify({
            "code": 1,
            "msg": "success",
            "data": reply
        })
    except Exception as e:
        return jsonify({
            "code": 0,
            "msg": "error",
            "data": f"处理请求时出错：{str(e)}",
        })

# 标准基础对话（系统+示例+近期+用户）
@app.route('/chat/standard', methods=['POST'])
def standard_talk():
    try:
        json_data = request.get_json()
        reply = get_standard_chat(json_data)
        return jsonify({
            "code": 1,
            "msg": "success",
            "data": reply
        })
    except Exception as e:
        return jsonify({
            "code": 0,
            "msg": "error",
            "data": f"处理请求时出错：{str(e)}",
        })

# # 健康记录时的一轮对话
# @app.route('/chat/health', methods=['POST'])
# def health_talk():
#     try:
#         data = request.get_json()
#         reply = get_health_record_chat(data)
#         return jsonify({
#             "code": 1,
#             "msg": "success",
#             "data": reply
#         })
#     except Exception as e:
#         return jsonify({
#             "code": 0,
#             "msg": "error",
#             "data": f"处理请求时出错：{str(e)}",
#         })

# keyword -------------------------------------------------------------------------------------------
# 获取两个关键词相似度
@app.route('/words', methods=['POST'])
def get_words_similarity():
    data = request.get_json()

    return jsonify({
        "code": 1,
        "msg": "success",
        "data": compute_word_similarity(data['word_a'], data['word_b']),
    })

# 获取一个关键词向量
@app.route('/vector', methods=['POST'])
def get_vector():
    data = request.get_json()
    vector = get_word_vector(data['word'])
    binary_data = vector.tobytes()
    # 将字节数据进行Base64编码，得到字符串
    encoded_data = base64.b64encode(binary_data).decode('utf-8')
    return jsonify({
        "code": 1,
        "msg": "success",
        "data": encoded_data
    })

# 获取两个向量相似度值
@app.route('/similarity', methods=['POST'])
def get_vector_similarity():
    data = request.get_json()

    # 将Base64字符串解码为字节
    vector1_bytes = base64.b64decode(data['vector1'])
    vector2_bytes = base64.b64decode(data['vector2'])

    # 从字节还原为numpy数组
    vector1 = np.frombuffer(vector1_bytes, dtype=np.float32)
    vector2 = np.frombuffer(vector2_bytes, dtype=np.float32)

    return jsonify({
        "code": 1,
        "msg": "success",
        "data": compute_vector_similarity(vector1, vector2)
    })

# 运行服务器 --------------------------------------------------------------------------------------

if __name__ == '__main__':
    # app.run(debug=True)
    app.run(debug=True, threaded=True, port=5000)
