"""
Customer Churn Prediction with KNN
Author: [Amal.D]
Description: Predict whether a telecom customer will churn using K-Nearest Neighbors
"""

import pandas as pd
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import (accuracy_score, precision_score, recall_score,
							 confusion_matrix, classification_report)

# ---------- Step 1: Load and explore ----------
df = pd.read_csv("WA_Fn-UseC_-Telco-Customer-Churn.csv")
print(df.shape)
print(df.dtypes)
print("Missing values per column:")
print(df.isnull().sum())
print("Churn percentages:")
print(df["Churn"].value_counts(normalize=True) * 100)

df.groupby("Contract")["Churn"].value_counts(normalize=True).unstack().plot(kind="bar")
plt.title("Churn rate by contract type")
plt.ylabel("Share of customers")
plt.tight_layout()
plt.savefig("churn_by_contract.png")
plt.close()

# ---------- Step 2: Preprocessing ----------
# TotalCharges is stored as text; blank spaces become NaN
df["TotalCharges"] = pd.to_numeric(df["TotalCharges"], errors="coerce")
print("Rows with missing TotalCharges:", df["TotalCharges"].isnull().sum())
df = df.dropna()

df["Churn"] = df["Churn"].map({"Yes": 1, "No": 0})
df = df.drop(columns=["customerID"])
df = pd.get_dummies(df, drop_first=True)

X = df.drop(columns=["Churn"])
y = df["Churn"]
print("X shape:", X.shape)

# ---------- Step 3: Split ----------
X_train, X_test, y_train, y_test = train_test_split(
	X, y, test_size=0.2, random_state=42, stratify=y
)
print(X_train.shape, X_test.shape)

# ---------- Step 4: Scale and train ----------
scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

knn = KNeighborsClassifier(n_neighbors=5)
knn.fit(X_train_scaled, y_train)

# ---------- Step 5: Evaluate ----------
y_pred = knn.predict(X_test_scaled)
print("Accuracy:", accuracy_score(y_test, y_pred))
print("Precision:", precision_score(y_test, y_pred))
print("Recall:", recall_score(y_test, y_pred))
print(confusion_matrix(y_test, y_pred))
print(classification_report(y_test, y_pred))

# ---------- Step 6: Compare K values ----------
results = []
for k in [1, 3, 5, 7, 9, 11, 15]:
	model = KNeighborsClassifier(n_neighbors=k)
	model.fit(X_train_scaled, y_train)
	pred = model.predict(X_test_scaled)
	results.append({
		"k": k,
		"accuracy": accuracy_score(y_test, pred),
		"precision": precision_score(y_test, pred),
		"recall": recall_score(y_test, pred),
	})

results_df = pd.DataFrame(results)
print(results_df.round(3))

results_df.set_index("k")[["accuracy", "precision", "recall"]].plot(marker="o")
plt.title("KNN performance by K (churn)")
plt.ylabel("Score")
plt.tight_layout()
plt.savefig("churn_k_comparison.png")
plt.close()

# ---------- Step 7: Analysis ----------
# See the written analysis in lab_proof.md
