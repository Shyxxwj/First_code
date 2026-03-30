import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# 1. 读取数据
file_path = '2024 QS World University Rankings.csv'
# header=0 读取第一行作为表头
df = pd.read_csv(file_path, header=0, low_memory=False)

# 2. 数据清洗
# 删除第一行（这一行通常是副标题，如 'rank display', 'ar score' 等）
df_clean = df.drop(0)

# 筛选出所有包含 "Score" 或 "SCORE" 的列（即各项得分列）
score_cols = [col for col in df_clean.columns if 'Score' in col or 'SCORE' in col]

# 将这些列转换为数字类型，无法转换的值（如 '-' 或空值）将被设为 NaN
for col in score_cols:
    df_clean[col] = pd.to_numeric(df_clean[col], errors='coerce')

# 3. 计算相关性矩阵
corr_matrix = df_clean[score_cols].corr()
print(corr_matrix)

# 为了图表美观，重命名列名为简称
short_names = {
    'Academic Reputation Score': 'Academic Rep',
    'Employer Reputation Score': 'Employer Rep',
    'Faculty Student Score': 'Faculty Student',
    'Citations per Faculty Score': 'Citations/Fac',
    'International Faculty Score': 'Intl Faculty',
    'International Students Score': 'Intl Student',
    'International Research Network Score': 'Intl Res Net',
    'Employment Outcomes Score': 'Emp Outcome',
    'Sustainability Score': 'Sustainability',
    'Overall SCORE': 'Overall'
}
corr_matrix.rename(index=short_names, columns=short_names, inplace=True)

# 4. 绘制热力图
plt.figure(figsize=(12, 10))
sns.heatmap(corr_matrix, annot=True, fmt=".2f", cmap='coolwarm', vmin=-1, vmax=1)
plt.title('Correlation Heatmap of QS World University Rankings 2024 Scores')
plt.tight_layout()

# 保存图片
plt.savefig('qs_rankings_heatmap.png')
plt.show()


