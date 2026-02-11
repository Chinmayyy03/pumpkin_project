# Importing the libraries
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import pickle
import warnings
warnings.filterwarnings('ignore')

# Import ML libraries
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import MinMaxScaler
from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier, GradientBoostingClassifier
from sklearn.naive_bayes import MultinomialNB
from sklearn.svm import SVC
from sklearn.metrics import accuracy_score, classification_report

# ============================================
# DATA COLLECTION & PREPARATION
# ============================================

# Read the dataset
print("Loading dataset...")
df = pd.read_excel('/home/claude/pumpkin_project/Pumpkin_Seeds_Dataset.xlsx')

print("Dataset loaded successfully!")
print(f"Dataset shape: {df.shape}")
print("\nFirst 5 rows:")
print(df.head())

# Check data info
print("\nDataset Info:")
print(df.info())

# Check for missing values
print("\nMissing values:")
print(df.isnull().sum())

# ============================================
# DATA PREPARATION
# ============================================

# Handling Outliers (Area column)
print("\n--- Handling Outliers ---")
Q1 = df["Area"].quantile(0.25)
Q3 = df["Area"].quantile(0.75)
IQR = Q3 - Q1
lower_bound = Q1 - 1.5 * IQR
upper_bound = Q3 + 1.5 * IQR

# Filter out outliers
df = df[(df["Area"] >= lower_bound) & (df["Area"] <= upper_bound)]
print(f"Dataset shape after removing outliers: {df.shape}")

# Scaling specific columns
print("\n--- Scaling columns ---")
columns_to_scale = ['Area', 'Perimeter', 'Major_Axis_Length']

scaler = MinMaxScaler()
df[columns_to_scale] = scaler.fit_transform(df[columns_to_scale])

print("Columns scaled successfully!")

# Dropping unnecessary columns
print("\n--- Dropping unnecessary columns ---")
df = df.drop(columns=['Convex_Area', 'Equiv_Diameter', 'Eccentricity', 'Minor_Axis_Length'])

print(f"Final dataset shape: {df.shape}")
print("\nFinal columns:")
print(df.head())

# ============================================
# EXPLORATORY DATA ANALYSIS
# ============================================

print("\n--- Descriptive Statistics ---")
print(df.describe())

# Visualizations
plt.figure(figsize=(10, 6))
sns.countplot(data=df, x='Class')
plt.title('Distribution of Pumpkin Seed Classes')
plt.savefig('/home/claude/pumpkin_project/class_distribution.png')
plt.close()

# Correlation heatmap
plt.figure(figsize=(10, 8))
numeric_df = df.select_dtypes(include=[np.number])
sns.heatmap(numeric_df.corr(), annot=True, linewidths=0.2, cmap='coolwarm')
plt.title('Correlation Heatmap')
plt.savefig('/home/claude/pumpkin_project/correlation_heatmap.png')
plt.close()

print("Visualizations saved!")

# ============================================
# SPLITTING DATA
# ============================================

print("\n--- Splitting data into train and test sets ---")

# Separate features and target
X = df.drop('Class', axis=1)
Y = df['Class']

# Encode target variable (Çerçevelik=0, Ürgüp Sivrisi=1)
Y = Y.map({'Çerçevelik': 0, 'Ürgüp Sivrisi': 1})

# Split the data
x_train, x_test, y_train, y_test = train_test_split(X, Y, test_size=0.2, random_state=30)

print(f"Training set: {x_train.shape}")
print(f"Test set: {x_test.shape}")

# ============================================
# MODEL BUILDING
# ============================================

models = {}
accuracies = {}

print("\n========================================")
print("TRAINING MODELS")
print("========================================\n")

# 1. Logistic Regression
print("1. Training Logistic Regression...")
logistic_regression = LogisticRegression(max_iter=1000)
logistic_regression.fit(x_train, y_train)
y_pred_lr = logistic_regression.predict(x_test)
acc_lr = accuracy_score(y_test, y_pred_lr)
models['Logistic Regression'] = logistic_regression
accuracies['Logistic Regression'] = acc_lr
print(f"   Accuracy: {acc_lr:.6f}")

# 2. Decision Tree
print("\n2. Training Decision Tree Classifier...")
decision_tree = DecisionTreeClassifier(random_state=30)
decision_tree.fit(x_train, y_train)
y_pred_dt = decision_tree.predict(x_test)
acc_dt = accuracy_score(y_test, y_pred_dt)
models['Decision Tree'] = decision_tree
accuracies['Decision Tree'] = acc_dt
print(f"   Accuracy: {acc_dt:.6f}")

# 3. Random Forest
print("\n3. Training Random Forest Classifier...")
random_forest = RandomForestClassifier(n_estimators=100, random_state=30)
random_forest.fit(x_train, y_train)
y_pred_rf = random_forest.predict(x_test)
acc_rf = accuracy_score(y_test, y_pred_rf)
models['Random Forest'] = random_forest
accuracies['Random Forest'] = acc_rf
print(f"   Accuracy: {acc_rf:.6f}")

# 4. Multinomial Naive Bayes
print("\n4. Training Multinomial Naive Bayes...")
nb = MultinomialNB()
nb.fit(x_train, y_train)
y_pred_nb = nb.predict(x_test)
acc_nb = accuracy_score(y_test, y_pred_nb)
models['Multinomial Naive Bayes'] = nb
accuracies['Multinomial Naive Bayes'] = acc_nb
print(f"   Accuracy: {acc_nb:.6f}")

# 5. Support Vector Machine
print("\n5. Training Support Vector Machine...")
svc = SVC(kernel='rbf', random_state=30)
svc.fit(x_train, y_train)
y_pred_svc = svc.predict(x_test)
acc_svc = accuracy_score(y_test, y_pred_svc)
models['Support Vector Machine'] = svc
accuracies['Support Vector Machine'] = acc_svc
print(f"   Accuracy: {acc_svc:.6f}")

# 6. Gradient Boosting Classifier
print("\n6. Training Gradient Boosting Classifier...")
gbc = GradientBoostingClassifier(n_estimators=100, random_state=30)
gbc.fit(x_train, y_train)
y_pred_gbc = gbc.predict(x_test)
acc_gbc = accuracy_score(y_test, y_pred_gbc)
models['Gradient Boosting'] = gbc
accuracies['Gradient Boosting'] = acc_gbc
print(f"   Accuracy: {acc_gbc:.6f}")

# ============================================
# MODEL COMPARISON
# ============================================

print("\n========================================")
print("MODEL COMPARISON")
print("========================================\n")

comparison_df = pd.DataFrame({
    'Model': list(accuracies.keys()),
    'Accuracy': list(accuracies.values())
})

comparison_df = comparison_df.sort_values('Accuracy', ascending=False)
print(comparison_df.to_string(index=False))

# Find best model
best_model_name = comparison_df.iloc[0]['Model']
best_model = models[best_model_name]
best_accuracy = comparison_df.iloc[0]['Accuracy']

print(f"\n🏆 Best Model: {best_model_name}")
print(f"   Accuracy: {best_accuracy:.6f}")

# ============================================
# SAVE THE BEST MODEL
# ============================================

print("\n--- Saving the best model ---")
with open('/home/claude/pumpkin_project/model.pkl', 'wb') as f:
    pickle.dump(best_model, f)

print(f"✓ Model saved as 'model.pkl'")
print(f"\nModel training complete! 🎉")
