import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import (
    r2_score,
    mean_squared_error,
    mean_absolute_error
)

df = pd.read_csv("uber.csv")

print("First Five Rows:")
print(df.head())

print("\nDataset Information:")
df.info()

print("\nMissing Values:")
print(df.isnull().sum())

print("\nOriginal Dataset Shape:", df.shape)

df.drop(
    columns=["Unnamed: 0", "key"],
    errors="ignore",
    inplace=True
)

df["pickup_datetime"] = pd.to_datetime(
    df["pickup_datetime"],
    errors="coerce"
)

df.dropna(inplace=True)

df["hour"] = df["pickup_datetime"].dt.hour
df["day"] = df["pickup_datetime"].dt.day
df["month"] = df["pickup_datetime"].dt.month
df["year"] = df["pickup_datetime"].dt.year
df["day_of_week"] = df["pickup_datetime"].dt.dayofweek

df.drop(columns=["pickup_datetime"], inplace=True)

df = df[df["fare_amount"] > 0]

df = df[df["passenger_count"].between(1, 6)]

df = df[
    df["pickup_longitude"].between(-75, -72) &
    df["dropoff_longitude"].between(-75, -72) &
    df["pickup_latitude"].between(40, 42) &
    df["dropoff_latitude"].between(40, 42)
].copy()

def calculate_distance(lat1, lon1, lat2, lon2):

    lat1, lon1, lat2, lon2 = map(
        np.radians, [lat1, lon1, lat2, lon2]
    )

    dlat = lat2 - lat1
    dlon = lon2 - lon1

    a = (
        np.sin(dlat / 2) ** 2 +
        np.cos(lat1) * np.cos(lat2) *
        np.sin(dlon / 2) ** 2
    )

    c = 2 * np.arcsin(np.sqrt(a))

    return 6371 * c


df["distance"] = calculate_distance(
    df["pickup_latitude"],
    df["pickup_longitude"],
    df["dropoff_latitude"],
    df["dropoff_longitude"]
)

df = df[df["distance"].between(0.1, 100)].copy()

print("\nDataset After Preprocessing:")
print(df.head())

print("\nDataset Shape:", df.shape)

plt.figure(figsize=(8, 5))

sns.boxplot(x=df["fare_amount"])

plt.title("Fare Amount Before Outlier Removal")
plt.xlabel("Fare Amount")

plt.show()

X = df.drop("fare_amount", axis=1)
y = df["fare_amount"]

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

print("\nTraining Data:", X_train.shape)
print("Testing Data:", X_test.shape)

Q1 = y_train.quantile(0.25)
Q3 = y_train.quantile(0.75)

IQR = Q3 - Q1

lower_limit = max(0, Q1 - 1.5 * IQR)
upper_limit = Q3 + 1.5 * IQR

print("\nLower Limit:", lower_limit)
print("Upper Limit:", upper_limit)

train_mask = y_train.between(
    lower_limit, upper_limit
)

X_train = X_train.loc[train_mask]
y_train = y_train.loc[train_mask]

print("\nTraining Shape After Outlier Removal:")
print(X_train.shape)

plt.figure(figsize=(8, 5))

sns.boxplot(x=y_train)

plt.title("Fare Amount After Outlier Removal")
plt.xlabel("Fare Amount")

plt.show()

correlation = df.corr(numeric_only=True)

print("\nCorrelation Matrix:")
print(correlation)

plt.figure(figsize=(10, 7))

sns.heatmap(
    correlation,
    annot=True,
    cmap="coolwarm",
    fmt=".2f"
)

plt.title("Correlation Heatmap")
plt.show()

lr = LinearRegression()

lr.fit(X_train, y_train)

lr_pred = lr.predict(X_test)

rf = RandomForestRegressor(
    n_estimators=100,
    max_depth=20,
    random_state=42,
    n_jobs=-1
)

rf.fit(X_train, y_train)

rf_pred = rf.predict(X_test)

def evaluate_model(name, y_test, y_pred):

    r2 = r2_score(y_test, y_pred)

    rmse = np.sqrt(
        mean_squared_error(y_test, y_pred)
    )

    mae = mean_absolute_error(
        y_test, y_pred
    )

    print("\n", name)

    print("R2 Score:", round(r2, 4))
    print("RMSE:", round(rmse, 4))
    print("MAE:", round(mae, 4))

    return [r2, rmse, mae]


lr_scores = evaluate_model(
    "Linear Regression",
    y_test,
    lr_pred
)

rf_scores = evaluate_model(
    "Random Forest Regression",
    y_test,
    rf_pred
)

results = pd.DataFrame(
    [lr_scores, rf_scores],

    columns=["R2 Score", "RMSE", "MAE"],

    index=[
        "Linear Regression",
        "Random Forest"
    ]
)

print("\nModel Comparison:")
print(results)

fig, axes = plt.subplots(1, 3, figsize=(15, 5))

for i, metric in enumerate(
    ["R2 Score", "RMSE", "MAE"]
):

    results[metric].plot(
        kind="bar",
        ax=axes[i],
        title=metric
    )

    axes[i].set_ylabel("Value")
    axes[i].tick_params(axis="x", rotation=20)

plt.tight_layout()
plt.show()

plt.figure(figsize=(8, 5))

plt.scatter(
    y_test,
    rf_pred,
    alpha=0.3
)

plt.xlabel("Actual Fare")
plt.ylabel("Predicted Fare")

plt.title("Random Forest: Actual vs Predicted")

plt.show()

print("\nFinal Model Comparison:")

if rf_scores[0] > lr_scores[0]:

    print("Random Forest performs better based on R2 Score.")

else:

    print("Linear Regression performs better based on R2 Score.")
