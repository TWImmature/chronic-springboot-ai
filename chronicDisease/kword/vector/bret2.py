import os
from sentence_transformers import SentenceTransformer
import numpy as np
from sklearn.metrics.pairwise import cosine_similarity
import matplotlib.pyplot as plt
import seaborn as sns
from typing import Tuple, Dict, Any, List

os.environ["HF_ENDPOINT"] = "https://hf-mirror.com"
os.environ["HF_TOKEN"] = os.getenv("HF_TOKEN", "")

class ChineseWordSimilarityAnalyzer:
    def __init__(self, model_name='sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2'):
        """
        初始化中文词语相似度分析器

        Args:
            model_name: 使用的预训练模型名称
        """
        # 加载中文文本向量化模型
        self.model = SentenceTransformer(model_name)
        self.vector_cache = {}  # 缓存已计算的向量，避免重复计算

    def get_word_vector(self, word: str) -> np.ndarray:
        """
        获取词语的向量表示
        同一词语输入会返回相同的向量结果

        Args:
            word: 中文词语

        Returns:
            词语的向量表示 (numpy数组)
        """
        # 检查缓存
        if word in self.vector_cache:
            return self.vector_cache[word]

        # 计算词语向量
        vector = self.model.encode(
            word,
            convert_to_numpy=True,
            normalize_embeddings=True
        )

        # 存入缓存
        self.vector_cache[word] = vector

        return vector

    def compute_similarity(self, word1: str, word2: str) -> float:
        """
        计算两个词语的余弦相似度
        Args:
            word1: 第一个词语
            word2: 第二个词语

        Returns:
            余弦相似度 (0-1之间)
        """
        # 获取词语向量
        vector1 = self.get_word_vector(word1)
        vector2 = self.get_word_vector(word2)

        # 计算余弦相似度
        similarity = float(np.dot(vector1, vector2))

        return similarity

    def analyze_word_pair(self, word1: str, word2: str) -> Dict[str, Any]:
        """
        分析一对词语的相似度，返回详细结果

        Args:
            word1: 第一个词语
            word2: 第二个词语

        Returns:
            包含分析结果的字典
        """
        # 计算相似度
        similarity = self.compute_similarity(word1, word2)

        # 获取向量
        vector1 = self.get_word_vector(word1)
        vector2 = self.get_word_vector(word2)

        # 判断相关程度
        if similarity >= 0.7:
            relation = "高度相关"
        elif similarity >= 0.5:
            relation = "中度相关"
        elif similarity >= 0.3:
            relation = "弱相关"
        else:
            relation = "基本不相关"

        return {
            "word1": word1,
            "word2": word2,
            "similarity": similarity,
            "relation": relation,
            "vector1": vector1,
            "vector2": vector2,
            "vector_dim": len(vector1)
        }

    def batch_analyze(self, word_pairs: List[Tuple[str, str, str]]) -> List[Dict[str, Any]]:
        """
        批量分析多对词语

        Args:
            word_pairs: 词语对列表，每个元素为(word1, word2, category)

        Returns:
            分析结果列表
        """
        results = []

        for word1, word2, category in word_pairs:
            analysis = self.analyze_word_pair(word1, word2)
            analysis["category"] = category
            results.append(analysis)

        return results

    def visualize_similarities(self, results: List[Dict[str, Any]], save_path: str = None):
        """
        可视化相似度结果

        Args:
            results: 分析结果列表
            save_path: 图片保存路径（可选）
        """
        # 准备数据
        word_pairs = [f"{r['word1']}-{r['word2']}" for r in results]
        similarities = [r["similarity"] for r in results]
        categories = [r.get("category", "未知") for r in results]

        # 创建图表
        fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(12, 10))

        # 1. 相似度柱状图
        colors = plt.cm.viridis(np.linspace(0.3, 0.9, len(similarities)))
        bars = ax1.barh(word_pairs, similarities, color=colors)
        ax1.set_xlabel('余弦相似度', fontsize=12)
        ax1.set_title('中文词语对相似度比较', fontsize=14, fontweight='bold')
        ax1.set_xlim(0, 1)

        # 添加相似度数值标签
        for bar, sim in zip(bars, similarities):
            width = bar.get_width()
            ax1.text(width + 0.01, bar.get_y() + bar.get_height() / 2,
                     f'{sim:.3f}', va='center', fontsize=9)

        # 2. 按类别分组的箱线图
        category_data = {}
        for cat, sim in zip(categories, similarities):
            if cat not in category_data:
                category_data[cat] = []
            category_data[cat].append(sim)

        categories_list = list(category_data.keys())
        data_list = [category_data[cat] for cat in categories_list]

        boxplot = ax2.boxplot(data_list, labels=categories_list, patch_artist=True)

        # 设置箱线图颜色
        colors = sns.color_palette("Set2", len(categories_list))
        for patch, color in zip(boxplot['boxes'], colors):
            patch.set_facecolor(color)

        ax2.set_ylabel('余弦相似度', fontsize=12)
        ax2.set_title('按关系类型分组的相似度分布', fontsize=14, fontweight='bold')
        ax2.set_ylim(0, 1)

        plt.tight_layout()

        if save_path:
            plt.savefig(save_path, dpi=300, bbox_inches='tight')
            print(f"图表已保存至: {save_path}")

        plt.show()


# 使用示例
if 1:
    # 创建分析器实例
    analyzer = ChineseWordSimilarityAnalyzer()

    # 定义测试用例
    test_cases = [
        ("菠萝", "凤梨", "同义词"),
        ("计算机", "电脑", "同义词"),
        ("出租车", "的士", "同义词"),
        ("自行车", "脚踏车", "同义词"),
        ("苹果", "水果", "上下位"),
        ("汽车", "交通工具", "上下位"),
        ("狗", "动物", "上下位"),
        ("玫瑰", "花", "上下位"),
        ("大", "小", "反义词"),
        ("快", "慢", "反义词"),
        ("高", "低", "反义词"),
        ("上", "下", "反义词"),
        ("医生", "医院", "相关"),
        ("学校", "学生", "相关"),
        ("猫", "老鼠", "相关(天敌)"),
        ("牛奶", "面包", "相关"),
        ("手机", "冰箱", "不相关"),
        ("天空", "汽车", "不相关"),
        ("桌子", "快乐", "不相关"),
        ("数学", "香蕉", "不相关"),
        ("喜欢", "喜爱", "近义词"),
        ("漂亮", "美丽", "近义词"),
        ("高兴", "快乐", "近义词"),
        ("悲伤", "难过", "近义词"),
    ]

    # 批量分析
    print("=" * 60)
    print("中文词语相似度分析结果")
    print("=" * 60)

    results = analyzer.batch_analyze(test_cases)

    # 显示结果表格
    print(f"{'词语对':<12} {'类型':<10} {'相似度':<8} {'关系判断':<10}")
    print("-" * 45)

    for result in results:
        word_pair = f"{result['word1']}-{result['word2']}"
        print(f"{word_pair:<12} {result['category']:<10} {result['similarity']:.4f}  {result['relation']:<10}")

    # 单个词语对分析示例
    print("\n" + "=" * 60)
    print("单个词语对详细分析示例")
    print("=" * 60)

    example = analyzer.analyze_word_pair("计算机", "电脑")
    print(f"词语1: {example['word1']}")
    print(f"词语2: {example['word2']}")
    print(f"相似度: {example['similarity']:.4f}")
    print(f"关系: {example['relation']}")
    print(f"向量维度: {example['vector_dim']}")
    print(f"词语1向量（前5维）: {example['vector1'][:5]}")
    print(f"词语2向量（前5维）: {example['vector2'][:5]}")

    # 可视化结果
    analyzer.visualize_similarities(results, save_path="word_similarity_analysis.png")