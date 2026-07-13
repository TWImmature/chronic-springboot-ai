import os
# 如需使用镜像或Token，请取消注释并修改下方配置
os.environ["HF_ENDPOINT"] = "https://hf-mirror.com"
os.environ["HF_TOKEN"] = os.getenv("HF_TOKEN", "")

from sentence_transformers import SentenceTransformer
import numpy as np

# 1. 初始化模型
# 模型加载只需一次，之后可重复使用
model = SentenceTransformer('sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2')
# model = SentenceTransformer('sentence-transformers/all-MiniLM-L6-v2')
# model = SentenceTransformer('sentence-transformers/all-mpnet-base-v2')
print("---模型加载完成---")


def get_word_vector(word: str) -> np.ndarray:
    """
    计算一个词语的向量表示。

    参数:
        word (str): 输入的词语。

    返回:
        np.ndarray: 词语的向量（已归一化），固定shape=384，
        示例`你好”的向量的前10个元素: `[ 0.05256179  0.04353533  0.06032613  0.0313939  -0.04811955
                                    -0.05125028 0.12375868  0.04027767 -0.04165106  0.03235021]`。
    """
    # 模型.encode() 默认支持单条文本，也支持批量
    vector = model.encode([word], convert_to_numpy=True, normalize_embeddings=True)[0]
    return vector


def compute_vector_similarity(vec_a: np.ndarray, vec_b: np.ndarray) -> float:
    """
    计算两个向量之间的余弦相似度。
    注意：此函数假设输入向量已被归一化。

    参数:
        vec_a (np.ndarray): 向量A。
        vec_b (np.ndarray): 向量B。

    返回:
        float: 余弦相似度，范围[-1, 1]，通常归一化后范围为[0,1]。
    """
    # 对于已归一化的向量，余弦相似度等价于点积
    similarity = np.dot(vec_a, vec_b)
    return float(similarity)


def compute_word_similarity(word_a: str, word_b: str) -> float:
    """
    计算两个词语之间的语义相似度。

    参数:
        word_a (str): 词语A。
        word_b (str): 词语B。

    返回:
        float: 两个词语的语义相似度。
    """
    # 获取向量
    vec_a = get_word_vector(word_a)
    vec_b = get_word_vector(word_b)
    # 计算相似度
    similarity = compute_vector_similarity(vec_a, vec_b)
    return similarity


# # 简单的使用示例
# if 1:
#     # 示例1: 获取单个词向量
#     vector_hello = get_word_vector("你好")
#     print(f"“你好”的向量维度: {vector_hello.shape}")
#
#     # 示例2: 计算两个词的相似度
#     sim = compute_word_similarity("苹果", "水果")
#     print(f"“苹果”与“水果”的相似度: {sim:.4f}")
#
#     # 示例3: 分步计算向量及相似度
#     vec1 = get_word_vector("高兴")
#     vec2 = get_word_vector("快乐")
#     vec_sim = compute_vector_similarity(vec1, vec2)
#     print(f"“高兴”与“快乐”的向量相似度: {vec_sim:.4f}")
#
# #%%
# vector_hello = get_word_vector("香蕉")
# print(f"“你好”的向量维度: {vector_hello.shape}")
# #%%
# vector_hello = get_word_vector("名字")
# print(f"“名字”的向量维度: {vector_hello.shape}")
# #%%

# #%%
# v = get_word_vector("我的名字叫林雪")
# print(f"“名字”的向量维度: {v.shape}")
# sim = compute_word_similarity("我喜欢吃苹果", "林雪不喜欢吃水果")
# print(f"test1相似度: {sim:.4f}")
# sim = compute_word_similarity("我的名字叫林雪", "林雪是我的朋友")
# print(f"test2相似度: {sim:.4f}")

# vector_hello = get_word_vector("你好")
# print(f"“你好”的向量维度: {vector_hello.shape}")
# print(f"`你好”的向量的前10个元素: `{vector_hello[:10]}`")
# sim = compute_word_similarity("苹果", "水果")
# print(f"“苹果”与“水果”的相似度: {sim:.4f}")
# vec1 = get_word_vector("苹果")
# vec2 = get_word_vector("水果")
# vec_sim = compute_vector_similarity(vec1, vec2)
# print(f"“苹果”与“水果”的向量相似度: {vec_sim:.4f}")
# #%%
# vector_hello = get_word_vector("你好")
# print(f"`你好”的向量的前10个元素: `{vector_hello[:10]}`")
# #%%

