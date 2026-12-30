import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
np.random.seed(42)
data = {
    'Maths': np.random.randint(50, 100, 10),
    'Physics': np.random.randint(50, 100, 10),
    'Computer': np.random.randint(50, 100, 10),
    'English': np.random.randint(50, 100, 10)
}
np.random.seed(42)
df = pd.DataFrame(data)
csv_path='student_scores.csv'
df.to_csv(csv_path,index=False)
data_array=np.loadtxt(csv_path,delimiter=',',skiprows=1)
correlation_matrix=np.corrcoef(data_array,rowvar=False)
subjects=['Maths','Physics','Computer','English']
print("\nCorrelation Matrix:")
print(correlation_matrix)
plt.figure(figsize=(8, 6))
sns.heatmap(
    correlation_matrix,
    annot=True,
    cmap='coolwarm',
    fmt='.2f',
    linewidths=0.5,
    xticklabels=subjects,
    yticklabels=subjects
)

plt.title('Correlation Matrix of Student Marks')
plt.xlabel('Subjects')
plt.ylabel('Subjects')
plt.tight_layout()
plt.show()