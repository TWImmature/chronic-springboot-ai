#%%
from text2vec import Word2Vec


def compute_emb(model):
    # Embed a list of sentences
    sentences = [
        '卡',
        '银行卡',
        '如何更换花呗绑定银行卡',
        '花呗更改绑定银行卡',
        'This framework generates embeddings for each input sentence',
        'Sentences are passed as a list of string.',
        'The quick brown fox jumps over the lazy dog.',
        '敏捷的棕色狐狸跳过了懒狗',
    ]
    sentence_embeddings = model.encode(sentences, show_progress_bar=True, normalize_embeddings=True)
    print(type(sentence_embeddings), sentence_embeddings.shape)

    # The result is a list of sentence embeddings as numpy arrays
    for sentence, embedding in zip(sentences, sentence_embeddings):
        print("Sentence:", sentence)
        print("Embedding shape:", embedding.shape)
        print("Embedding head:", embedding[:10])
        print()



w2v_model = Word2Vec("w2v-light-tencent-chinese")
compute_emb(w2v_model)

#%%
# w1 = "菠萝"
# w2 = "凤梨"
# e1 = w2v_model.encode(w1)
# e2 = w2v_model.encode(w2)
import numpy as np

# 编码两个词
w1 = "菠萝"
w2 = "凤梨"
e1 = w2v_model.encode(w1, normalize_embeddings=True)
e2 = w2v_model.encode(w2, normalize_embeddings=True)

# 计算余弦相似度
similarity = np.dot(e1, e2) / (np.linalg.norm(e1) * np.linalg.norm(e2))

print(f"'{w1}' 和 '{w2}' 的语义相似度: {similarity:.4f}")

#%%

from sklearn.metrics.pairwise import cosine_similarity
import matplotlib.pyplot as plt
import seaborn as sns

# 定义测试用例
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

# 计算相似度
results = []
categories = {}
max_len = max(len(tc[0]) + len(tc[1]) for tc in test_cases) + 4

print("=" * 60)
print(f"{'词语对':<{max_len}} {'类型':<10} 相似度")
print("=" * 60)

for w1, w2, cat in test_cases:
    # 编码
    e1 = w2v_model.encode(w1, normalize_embeddings=True)
    e2 = w2v_model.encode(w2, normalize_embeddings=True)

    # 计算余弦相似度
    sim = np.dot(e1, e2)  # 已归一化，所以点积就是余弦相似度

    # 保存结果
    results.append((w1, w2, cat, sim))

    # 按类别分组
    if cat not in categories:
        categories[cat] = []
    categories[cat].append(sim)

    # 打印结果
    pair_str = f"'{w1}' vs '{w2}'"
    print(f"{pair_str:<{max_len}} {cat:<10} {sim:>8.4f}")

print("=" * 60)

# 统计分析
print("\n📊 分类别统计:")
print("-" * 40)
for cat, sim_list in categories.items():
    avg_sim = np.mean(sim_list)
    std_sim = np.std(sim_list)
    print(f"{cat:>10}: 平均相似度 = {avg_sim:.4f} (±{std_sim:.4f})")
    print(f"          详情: {[f'{s:.3f}' for s in sim_list]}")

# 可视化
plt.figure(figsize=(12, 6))

# 创建分组数据
data_for_box = []
labels = []
for cat, sim_list in categories.items():
    data_for_box.append(sim_list)
    labels.append(f"{cat}\n(n={len(sim_list)})")

# 箱线图
plt.subplot(1, 2, 1)
plt.boxplot(data_for_box, labels=labels)
plt.title('不同类别词语对的相似度分布')
plt.ylabel('余弦相似度')
plt.xticks(rotation=45)
plt.grid(True, alpha=0.3)
plt.ylim(-0.5, 1.0)

# 分组条形图
plt.subplot(1, 2, 2)
x_pos = np.arange(len(labels))
means = [np.mean(data) for data in data_for_box]
stds = [np.std(data) for data in data_for_box]

plt.bar(x_pos, means, yerr=stds, capsize=5, alpha=0.7, color=['skyblue', 'lightgreen', 'lightcoral', 'gold', 'violet'])
plt.xticks(x_pos, labels, rotation=45)
plt.title('不同类别的平均相似度')
plt.ylabel('平均余弦相似度')
plt.ylim(0, 1.0)
plt.grid(True, alpha=0.3, axis='y')

plt.tight_layout()
plt.show()

# 输出最有意义的结果
print("\n✅ 模型表现分析:")
print("-" * 40)

# 找出最高相似度对
sorted_results = sorted(results, key=lambda x: x[3], reverse=True)
print("最高相似度前5:")
for i, (w1, w2, cat, sim) in enumerate(sorted_results[:5], 1):
    print(f"{i}. '{w1}' - '{w2}' ({cat}): {sim:.4f}")

# 找出最低相似度对
print("\n最低相似度前5:")
for i, (w1, w2, cat, sim) in enumerate(sorted_results[-5:], 1):
    print(f"{i}. '{w1}' - '{w2}' ({cat}): {sim:.4f}")

# 检查模型是否合理
print("\n🔍 合理性检查:")
print("-" * 40)

# 同义词应该比不相关的词相似度高
synonym_avg = np.mean(categories.get("同义词", []))
unrelated_avg = np.mean(categories.get("不相关", []))
if synonym_avg > unrelated_avg + 0.3:  # 设置阈值
    print(f"✓ 同义词相似度({synonym_avg:.3f})显著高于不相关词({unrelated_avg:.3f})")
else:
    print(f"✗ 同义词相似度({synonym_avg:.3f})与不相关词({unrelated_avg:.3f})差异不够明显")

# 反义词应该有中等相似度（在向量空间中，反义词通常有中等相关度）
antonym_avg = np.mean(categories.get("反义词", []))
if 0.3 < antonym_avg < 0.7:  # 反义词通常有中等相关
    print(f"✓ 反义词相似度({antonym_avg:.3f})在合理范围内")
else:
    print(f"⚠ 反义词相似度({antonym_avg:.3f})可能超出预期范围")

# 上下位关系应该有较高相似度
hyponym_avg = np.mean(categories.get("上下位", []))
if hyponym_avg > 0.5:
    print(f"✓ 上下位关系相似度({hyponym_avg:.3f})合理")
else:
    print(f"⚠ 上下位关系相似度({hyponym_avg:.3f})可能偏低")

#%%