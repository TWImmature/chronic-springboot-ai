#%%
from kword.vector.wordVector import *

# 100个中文近义词语对
synonym_pairs = [
    ("高兴", "快乐"), ("悲伤", "难过"), ("美丽", "漂亮"), ("聪明", "智慧"),
    ("勇敢", "英勇"), ("安静", "宁静"), ("帮助", "援助"), ("变化", "改变"),
    ("才能", "才华"), ("参加", "参与"), ("崇高", "高尚"), ("单纯", "纯真"),
    ("道路", "途径"), ("等待", "等候"), ("敌人", "对手"), ("短暂", "短促"),
    ("恩情", "恩惠"), ("发表", "发布"), ("繁荣", "兴旺"), ("愤怒", "恼怒"),
    ("丰富", "丰厚"), ("改正", "纠正"), ("感激", "感谢"), ("歌唱", "歌颂"),
    ("公平", "公正"), ("关怀", "关心"), ("光辉", "光芒"), ("规矩", "规则"),
    ("害羞", "羞涩"), ("缓慢", "迟缓"), ("幻想", "梦想"), ("回顾", "回忆"),
    ("机会", "机遇"), ("坚定", "坚决"), ("艰难", "困难"), ("检查", "检验"),
    ("简单", "容易"), ("建设", "建造"), ("骄傲", "自豪"), ("教导", "教育"),
    ("借助", "凭借"), ("进步", "前进"), ("经历", "经验"), ("竞赛", "比赛"),
    ("巨大", "庞大"), ("惧怕", "害怕"), ("捐赠", "捐献"), ("开展", "展开"),
    ("渴望", "期望"), ("肯定", "确定"), ("扩大", "扩张"), ("浪费", "挥霍"),
    ("理解", "了解"), ("力量", "力气"), ("灵活", "灵巧"), ("满足", "满意"),
    ("茂盛", "繁茂"), ("渺小", "微小"), ("明白", "清楚"), ("陌生", "生疏"),
    ("盼望", "期盼"), ("培养", "培育"), ("疲倦", "疲劳"), ("贫穷", "贫困"),
    ("破坏", "损坏"), ("普通", "平凡"), ("强制", "强迫"), ("勤奋", "勤勉"),
    ("轻蔑", "轻视"), ("热情", "热忱"), ("仁慈", "善良"), ("忍耐", "忍受"),
    ("深刻", "深入"), ("失望", "绝望"), ("时代", "时期"), ("适当", "合适"),
    ("舒服", "舒适"), ("思考", "思索"), ("损害", "伤害"), ("特别", "特殊"),
    ("痛苦", "苦痛"), ("推辞", "推却"), ("完备", "完善"), ("危险", "风险"),
    ("维护", "保护"), ("温柔", "温和"), ("稳定", "稳固"), ("喜欢", "喜爱"),
    ("细微", "细小"), ("鲜艳", "艳丽"), ("信任", "信赖"), ("迅速", "快速"),
    ("优秀", "杰出"), ("忧愁", "忧虑"), ("珍贵", "宝贵"), ("镇静", "镇定"),
    ("正确", "准确"), ("忠诚", "忠实"), ("周密", "严密"), ("卓越", "非凡"),
]

# 计算所有近义词对的相似度
high_similarity_count = 0
results = []

print("中文近义词相似度计算结果：")
print("-" * 50)

for i, (word_a, word_b) in enumerate(synonym_pairs, 1):
    similarity = compute_word_similarity(word_a, word_b)
    results.append((word_a, word_b, similarity))

    if similarity > 0.65:
        high_similarity_count += 1

    print(f"{i:2d}. {word_a} vs {word_b}: {similarity:.4f} {'✓' if similarity > 0.85 else ''}")

print("-" * 50)
print(f"\n总计 {len(synonym_pairs)} 对近义词中，相似度大于0.85的有 {high_similarity_count} 对")
print(f"高相似度比例: {high_similarity_count / len(synonym_pairs) * 100:.1f}%")

# 统计分析
similarities = [r[2] for r in results]
print(f"\n相似度统计：")
print(f"  平均相似度: {np.mean(similarities):.4f}")
print(f"  中位数相似度: {np.median(similarities):.4f}")
print(
    f"  最高相似度: {np.max(similarities):.4f} (词语对: {synonym_pairs[similarities.index(np.max(similarities))][0]}-{synonym_pairs[similarities.index(np.max(similarities))][1]})")
print(
    f"  最低相似度: {np.min(similarities):.4f} (词语对: {synonym_pairs[similarities.index(np.min(similarities))][0]}-{synonym_pairs[similarities.index(np.min(similarities))][1]})")

#%%
from kword.vector.wordVector import *
import random

# 创建中文词语库，用于随机选取
word_pool = [
    "电脑", "手机", "书本", "桌子", "椅子", "阳光", "雨水", "天空", "大地", "海洋",
    "快乐", "悲伤", "愤怒", "恐惧", "惊讶", "苹果", "香蕉", "汽车", "飞机", "火车",
    "学习", "工作", "休息", "旅行", "音乐", "电影", "运动", "美食", "健康", "疾病",
    "和平", "战争", "成功", "失败", "爱情", "友情", "亲情", "自然", "科技", "艺术",
    "春天", "夏天", "秋天", "冬天", "花朵", "树木", "河流", "山脉", "城市", "乡村",
    "过去", "未来", "现实", "梦境", "思考", "记忆", "想象", "逻辑", "直觉", "感觉",
    "红色", "蓝色", "绿色", "白色", "黑色", "声音", "气味", "味道", "温度", "湿度",
    "金钱", "时间", "空间", "能量", "物质", "精神", "文化", "历史", "科学", "宗教",
    "自由", "平等", "正义", "真理", "美丽", "善良", "智慧", "勇气", "诚实", "谦虚",
    "软件", "硬件", "网络", "数据", "算法", "程序", "系统", "用户", "界面", "功能"
]

# 生成100对随机词语对
random_pairs = []
for _ in range(100):
    word_a = random.choice(word_pool)
    word_b = random.choice(word_pool)
    random_pairs.append((word_a, word_b))

# 计算所有随机词语对的相似度
high_similarity_count = 0
results = []

print("随机中文词语相似度计算结果：")
print("-" * 50)

for i, (word_a, word_b) in enumerate(random_pairs, 1):
    similarity = compute_word_similarity(word_a, word_b)
    results.append((word_a, word_b, similarity))

    if similarity > 0.85:
        high_similarity_count += 1

    print(f"{i:2d}. {word_a} vs {word_b}: {similarity:.4f} {'✓' if similarity > 0.85 else ''}")

print("-" * 50)
print(f"\n总计 {len(random_pairs)} 对随机词语中，相似度大于0.85的有 {high_similarity_count} 对")
print(f"高相似度比例: {high_similarity_count / len(random_pairs) * 100:.1f}%")

# 统计分析
similarities = [r[2] for r in results]
print(f"\n相似度统计：")
print(f"  平均相似度: {np.mean(similarities):.4f}")
print(f"  中位数相似度: {np.median(similarities):.4f}")
print(
    f"  最高相似度: {np.max(similarities):.4f} (词语对: {results[similarities.index(np.max(similarities))][0]}-{results[similarities.index(np.max(similarities))][1]})")
print(
    f"  最低相似度: {np.min(similarities):.4f} (词语对: {results[similarities.index(np.min(similarities))][0]}-{results[similarities.index(np.min(similarities))][1]})")

# 额外分析：显示相似度最高和最低的5对
print(f"\n相似度最高的5对随机词语：")
top5_indices = np.argsort(similarities)[-5:][::-1]
for idx in top5_indices:
    word_a, word_b, sim = results[idx]
    print(f"  {word_a} - {word_b}: {sim:.4f}")

print(f"\n相似度最低的5对随机词语：")
bottom5_indices = np.argsort(similarities)[:5]
for idx in bottom5_indices:
    word_a, word_b, sim = results[idx]
    print(f"  {word_a} - {word_b}: {sim:.4f}")

# sim1 = compute_word_similarity("下班了？今天还挺早。", "嗯，活儿干完了。你吃饭没？")
# print(f"相似度: {sim1:.4f}")
# sim2 = compute_word_similarity("下班了？今天还挺早。", "好的。我在靠窗这桌等你。")
# print(f"相似度: {sim2:.4f}")
# # 相似度: 0.4624
# # 相似度: 0.3868
#
# #%%
#
# sim1 = compute_word_similarity("q:下班了？今天还挺早。 a:嗯，活儿干完了。你吃饭没？", "q:没呢，正想约你一起。 a:行啊，老地方那家面馆？")
# print(f"相似度: {sim1:.4f}")
# sim2 = compute_word_similarity("q:下班了？今天还挺早。 a:嗯，活儿干完了。你吃饭没？", "q:什么片啊？好看的话我也去。 a:好像是个动画片，回头看了告诉你。")
# print(f"相似度: {sim2:.4f}")
# # 相似度: 0.6699
# # 相似度: 0.5593
# #%%
# vector1 = get_word_vector("你好")
# binary_data = vector1.tobytes()
# vector_restored = np.frombuffer(binary_data, dtype=vector1.dtype)
#
# vector2= get_word_vector("你好")
# print(vector_restored == vector2)
# print(compute_vector_similarity(vector1, vector2))
# print(compute_vector_similarity(vector_restored, vector2))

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