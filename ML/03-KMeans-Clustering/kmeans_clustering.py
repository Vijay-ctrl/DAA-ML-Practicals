
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans

data = pd.read_csv(
    "sales_data_sample.csv",
    encoding="unicode_escape"
)

print("First five rows:")
print(data.head())

features = ["QUANTITYORDERED", "PRICEEACH", "SALES"]

X = data[features].copy()

X = X.replace([np.inf, -np.inf], np.nan)
X = X.fillna(X.median())

scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

wcss = []

for k in range(1, 11):
    kmeans = KMeans(
        n_clusters=k,
        random_state=42,
        n_init=10
    )

    kmeans.fit(X_scaled)
    wcss.append(kmeans.inertia_)

plt.figure(figsize=(8, 5))
plt.plot(range(1, 11), wcss, marker="o")

plt.title("Elbow Method")
plt.xlabel("Number of Clusters (K)")
plt.ylabel("WCSS")
plt.xticks(range(1, 11))
plt.grid(True)
plt.show()

optimal_k = 3

kmeans = KMeans(
    n_clusters=optimal_k,
    random_state=42,
    n_init=10
)

data["Cluster"] = kmeans.fit_predict(X_scaled)

print("\nCluster Assignments:")
print(data[
    ["QUANTITYORDERED", "PRICEEACH", "SALES", "Cluster"]
].head(10))

print("\nNumber of records in each cluster:")
print(data["Cluster"].value_counts().sort_index())

print("\nCluster-wise Average:")
print(data.groupby("Cluster")[features].mean().round(2))

plt.figure(figsize=(8, 5))

sns.scatterplot(
    data=data,
    x="QUANTITYORDERED",
    y="SALES",
    hue="Cluster",
    palette="viridis",
    s=60
)

plt.title("K-Means Clustering of Sales Data")
plt.xlabel("Quantity Ordered")
plt.ylabel("Sales")
plt.legend(title="Cluster")
plt.grid(True)
plt.show()