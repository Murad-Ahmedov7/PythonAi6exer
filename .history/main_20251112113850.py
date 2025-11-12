import numpy as np
import matplotlib.pyplot as plt
import pandas as pd



import pandas as pd
import matplotlib.pyplot as plt

# Excel faylını oxumaq
df = pd.read_excel('height_distribution_samples.xlsx')

# Histogramlar üçün rənglər və etiketlər
colors = ['skyblue', 'salmon', 'lightgreen']
labels = ['Normal (mean=170, std=10)', 'Uniform (150-190)', 'Poisson (λ=2+170)']

# Histogram çəkmək
plt.figure(figsize=(10,6))

for col, color, label in zip(df.columns, colors, labels):
    plt.hist(df[col], bins=15, alpha=0.6, color=color, edgecolor='black', label=label)

plt.title("Human Height Distributions")
plt.xlabel("Height (cm)")
plt.ylabel("Frequency")
plt.legend()
plt.show()
