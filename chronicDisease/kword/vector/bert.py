import os

# 1. 设置镜像源
os.environ["HF_ENDPOINT"] = "https://hf-mirror.com"

# 2. 【新增】设置 Token (解除限流的关键)
# 请把引号里的内容换成你刚才复制的 hf_ 开头的字符串
os.environ["HF_TOKEN"] = os.getenv("HF_TOKEN", "")

# 3. 导入 unsloth (这行必须在上面两行之后)
from unsloth import FastLanguageModel
import torch

from sentence_transformers import SentenceTransformer
import numpy as np
from sklearn.metrics.pairwise import cosine_similarity
import matplotlib.pyplot as plt
import seaborn as sns

# 加载中文SBERT模型
# 推荐使用以下模型之一：
# 1. 'paraphrase-multilingual-MiniLM-L12-v2' (多语言，速度快)
# 2. 'sentence-transformers/paraphrase-multilingual-mpnet-base-v2' (效果更好但稍慢)
# 3. 'sbert-chinese-qmcj-v1' (专门用于中文相似度)

# model = SentenceTransformer('sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2')
# model = SentenceTransformer('sentence-transformers/all-MiniLM-L6-v2')
model = SentenceTransformer('sentence-transformers/all-mpnet-base-v2')

# 定义与之前相同的测试用例
test_cases = [
    # 同义词/同一概念
    ("菠萝", "凤梨", "同义词"),
    ("计算机", "电脑", "同义词"),
    ("出租车", "的士", "同义词"),
    ("自行车", "脚踏车", "同义词"),

    # 相关词/上下位关系
    ("苹果", "水果", "上下位"),
    ("汽车", "交通工具", "上下位"),
    ("狗", "动物", "上下位"),
    ("玫瑰", "花", "上下位"),

    # 反义词
    ("大", "小", "反义词"),
    ("快", "慢", "反义词"),
    ("高", "低", "反义词"),
    ("上", "下", "反义词"),

    # 相关但不相同
    ("医生", "医院", "相关"),
    ("学校", "学生", "相关"),
    ("猫", "老鼠", "相关(天敌)"),
    ("牛奶", "面包", "相关"),

    # 不相关/随机
    ("手机", "冰箱", "不相关"),
    ("天空", "汽车", "不相关"),
    ("桌子", "快乐", "不相关"),
    ("数学", "香蕉", "不相关"),

    # 同一词不同形式
    ("喜欢", "喜爱", "近义词"),
    ("漂亮", "美丽", "近义词"),
    ("高兴", "快乐", "近义词"),
    ("悲伤", "难过", "近义词"),
]

# 批量编码以提高效率
sentences1 = [tc[0] for tc in test_cases]
sentences2 = [tc[1] for tc in test_cases]
categories = [tc[2] for tc in test_cases]

# 编码所有句子
embeddings1 = model.encode(sentences1, convert_to_numpy=True, normalize_embeddings=True)
embeddings2 = model.encode(sentences2, convert_to_numpy=True, normalize_embeddings=True)

# 计算余弦相似度
similarities = np.sum(embeddings1 * embeddings2, axis=1)

# 显示结果
max_len = max(len(tc[0]) + len(tc[1]) for tc in test_cases) + 4
print("=" * 60)
print(f"{'词语对':<{max_len}} {'类型':<10} 相似度")
print("=" * 60)

results = []
category_sims = {}

for i, (s1, s2, cat) in enumerate(test_cases):
    sim = similarities[i]
    results.append((s1, s2, cat, sim))

    if cat not in category_sims:
        category_sims[cat] = []
    category_sims[cat].append(sim)

    pair_str = f"'{s1}' vs '{s2}'"
    print(f"{pair_str:<{max_len}} {cat:<10} {sim:>8.4f}")

print("=" * 60)

# 统计分析
print("\n📊 SBERT模型 - 分类别统计:")
print("-" * 40)
for cat, sim_list in category_sims.items():
    avg_sim = np.mean(sim_list)
    std_sim = np.std(sim_list)
    print(f"{cat:>10}: 平均相似度 = {avg_sim:.4f} (±{std_sim:.4f})")
    print(f"          详情: {[f'{s:.3f}' for s in sim_list]}")

# 评估模型性能
print("\n🔍 SBERT模型合理性检查:")
print("-" * 40)

# 检查同义词与不相关词的差异
synonym_avg = np.mean(category_sims.get("同义词", []))
unrelated_avg = np.mean(category_sims.get("不相关", []))
diff = synonym_avg - unrelated_avg

if diff > 0.4:
    rating = "优秀"
elif diff > 0.3:
    rating = "良好"
elif diff > 0.2:
    rating = "一般"
else:
    rating = "较差"

print(f"同义词 vs 不相关词差异: {diff:.4f} ({rating})")
print(f"  同义词平均: {synonym_avg:.4f}")
print(f"  不相关词平均: {unrelated_avg:.4f}")

# 检查反义词
antonym_avg = np.mean(category_sims.get("反义词", []))
if 0.3 < antonym_avg < 0.7:
    print(f"✓ 反义词相似度({antonym_avg:.3f})在合理范围内")
else:
    print(f"⚠ 反义词相似度({antonym_avg:.3f})可能超出预期范围")

# 可视化对比
sorted_results = sorted(results, key=lambda x: x[3], reverse=True)
print("\n✅ 最高相似度前5:")
for i, (w1, w2, cat, sim) in enumerate(sorted_results[:5], 1):
    print(f"{i}. '{w1}' - '{w2}' ({cat}): {sim:.4f}")

print("\n❌ 最低相似度前5:")
for i, (w1, w2, cat, sim) in enumerate(sorted_results[-5:], 1):
    print(f"{i}. '{w1}' - '{w2}' ({cat}): {sim:.4f}")

