import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

df = pd.read_csv('your_dataset.csv')
print(df.info())
print(df.isnull().sum())

df = df.drop_duplicates()

for col in df.select_dtypes(include=['number']).columns:
  df[col] = df[col].fillna(df[col].median())

for col in df.select_dtypes(include=['object']).columns:
  if not df[col].mode().empty:
    df[col] = df[col].fillna(df[col].mode()[0])

col_name = 'numeric_column'
if col_name in df.columns:
  Q1 = df[col_name].quantile(0.25)
  Q3 = df[col_name].quantile(0.75)
  IQR = Q3 - Q1
  lower_bound = Q1 - 1.5 * IQR
  upper_bound = Q3 + 1.5 * IQR
  df = df[(df[col_name] >= lower_bound) & (df[col_name] <= upper_bound)]

df.to_csv('cleaned_dataset.csv', index=False)

sns.set_theme(style='whitegrid')

if 'numeric_column' in df.columns:
  plt.figure(figsize=(8, 5))
  sns.histplot(df['numeric_column'], kde=True, color='skyblue')
  plt.title('Distribution of Numeric Column')
  plt.tight_layout()
  plt.savefig('chart1_distribution.png')
  plt.show()

if 'category_column' in df.columns and 'numeric_column' in df.columns:
  plt.figure(figsize=(8, 5))
  sns.barplot(
      x='category_column', y='numeric_column', data=df, estimator=sum, errorbar=None
  )
  plt.title('Total by Category')
  plt.xticks(rotation=45)
  plt.tight_layout()
  plt.savefig('chart2_category.png')
  plt.show()

numeric_df = df.select_dtypes(include=['number'])
if not numeric_df.empty and numeric_df.shape[1] > 1:
  plt.figure(figsize=(8, 6))
  sns.heatmap(numeric_df.corr(), annot=True, cmap='coolwarm', fmt='.2f')
  plt.title('Correlation Heatmap')
  plt.tight_layout()
  plt.savefig('chart3_heatmap.png')
  plt.show()
