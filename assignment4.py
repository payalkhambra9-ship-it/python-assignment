import pandas as pd

# Ques 1. Iris Dataset   
# a. Load the dataset into Pandas.

from sklearn import datasets
from sklearn.model_selection import train_test_split
from sklearn.svm import SVC
from sklearn.metrics import accuracy_score, log_loss

# Load Iris dataset
iris = datasets.load_iris()

# Convert to DataFrame
df = pd.DataFrame(iris.data, columns=iris.feature_names)
df['species'] = iris.target

print(df.head())

# b. Perform basic exploration: 
# • Check shape 
# • Check missing values 
# • Display summary statistics 

import seaborn as sns

#shape
print("Shape:", df.shape)

#Missing Values
print("Missing Values:\n", df.isnull().sum())

#Summary Statistics
print("Summary Statistics:\n", df.describe())

# c. Filter the dataset: 
# • Keep only two species of your choice. 
# • Filter rows where petal length is greater than the dataset 
# mean.

# Keep only two species of your choice
df_filtered = df[df['species'].isin([1, 2])]

print("Shape after selecting two species:", df_filtered.shape)

# Calculate mean from ONLY selected species
mean_petal_length = df_filtered['petal length (cm)'].mean()

# Filter rows where petal length is greater than the dataset mean
df_filtered = df_filtered[df_filtered['petal length (cm)'] > mean_petal_length]

print("Class distribution after filtering:")
print(df_filtered['species'].value_counts())

#d. Apply a Classification Model to predict species. 
# • SVM

X = df_filtered.drop('species', axis=1)
y = df_filtered['species']

#e. Split dataset into training and testing sets. 

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.3, random_state=42, stratify=y
)

model = SVC(probability=True)

model.fit(X_train, y_train)

y_pred = model.predict(X_test)
y_prob = model.predict_proba(X_test)

# f. Evaluate model using: 
# • Accuracy 
accuracy = accuracy_score(y_test, y_pred)
print("Accuracy:", accuracy)

# • Loss 
loss = log_loss(y_test, y_prob)
print("Log Loss:", loss)

# Brief Explanation

# SVM (Support Vector Machine) is a supervised learning algorithm used for classification tasks. 
# It works by finding the optimal hyperplane that separates different classes with maximum margin. 
# In this assignment, SVM was used to classify iris species based on flower features. 
# The dataset was filtered to include only two species to simplify binary classification. 
# The model was evaluated using Accuracy and Log Loss to measure prediction performance.


import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Ques 1. Iris Dataset   
# a. Load the dataset into Pandas.

from sklearn import datasets
from sklearn.model_selection import train_test_split
from sklearn.svm import SVC
from sklearn.metrics import accuracy_score, log_loss

# Load Iris dataset
iris = datasets.load_iris()

# Convert to DataFrame
df = pd.DataFrame(iris.data, columns=iris.feature_names)
df['species'] = iris.target

print(df.head())

# b. Perform basic exploration: 
# • Check shape 
# • Check missing values 
# • Display summary statistics 

#shape
print("Shape:", df.shape)

#Missing Values
print("Missing Values:\n", df.isnull().sum())

#Summary Statistics
print("Summary Statistics:\n", df.describe())

# c. Filter the dataset: 
# • Keep only two species of your choice. 
# • Filter rows where petal length is greater than the dataset 
# mean.

# Keep only two species of your choice
df_filtered = df[df['species'].isin([1, 2])]
print("Shape after selecting two species:", df_filtered.shape)

# Calculate mean from ONLY selected species
mean_petal_length = df_filtered['petal length (cm)'].mean()

# Filter rows where petal length is greater than the dataset mean
df_filtered = df_filtered[df_filtered['petal length (cm)'] > mean_petal_length]

print("Class distribution after filtering:")
print(df_filtered['species'].value_counts())

#d. Apply a Classification Model to predict species. 
# • SVM

X = df_filtered.drop('species', axis=1)
y = df_filtered['species']

#e. Split dataset into training and testing sets. 

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.3, random_state=42, stratify=y
)

model = SVC(probability=True)

model.fit(X_train, y_train)

y_pred = model.predict(X_test)
y_prob = model.predict_proba(X_test)

# f. Evaluate model using: 
# • Accuracy 
accuracy = accuracy_score(y_test, y_pred)
print("Accuracy:", accuracy)

# • Loss 
loss = log_loss(y_test, y_prob)
print("Log Loss:", loss)

# Brief Explanation

# SVM (Support Vector Machine) is a supervised learning algorithm used for classification tasks. It works by finding the optimal hyperplane that separates different classes with maximum margin. In this assignment, SVM was used to classify iris species based on flower features. The dataset was filtered to include only two species to simplify binary classification. The model was evaluated using Accuracy and Log Loss to measure prediction performance.

# Ques 2. Boston Housing Dataset 

# a. Load dataset using Pandas.

from sklearn.datasets import fetch_california_housing

housing_data = fetch_california_housing(as_frame=True)
boston = housing_data.frame

print(boston.head())

# b. Perform: 
# • Null value check 
print("Null Values:\n", boston.isnull().sum())

# • Correlation analysis 
plt.figure(figsize=(10,8))
sns.heatmap(boston.corr(), annot=True, cmap="coolwarm")
plt.show()

# c. Filter dataset: 
# • Select houses where median income is above average.

mean_income = boston['MedInc'].mean()
boston_filtered = boston[boston['MedInc'] > mean_income]
print("Filtered Shape:", boston_filtered.shape)

# d. Apply a Regression Model to predict house prices. 
# • Linear Regression 

from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

X = boston_filtered.drop('MedHouseVal', axis=1)
y = boston_filtered['MedHouseVal']

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.3, random_state=42
)

model = LinearRegression()
model.fit(X_train, y_train)

y_pred = model.predict(X_test)

# e. Evaluate using: 
# • Mean Absolute Error (MAE) 
mae = mean_absolute_error(y_test, y_pred)
print("MAE:", mae)

# • Mean Squared Error (MSE) 
mse = mean_squared_error(y_test, y_pred)
print("MSE:", mse)

# • R² Score 
r2 = r2_score(y_test, y_pred)
print("R2 Score:", r2)

# • Actual vs Predicted Scatter Plot 
plt.figure()
plt.scatter(y_test, y_pred)
plt.xlabel("Actual Prices")
plt.ylabel("Predicted Prices")
plt.title("Actual vs Predicted Prices")
plt.show()

# Brief Explanation 

# Linear Regression is a supervised learning algorithm used for predicting continuous values. It models the relationship between independent variables and a dependent variable using a linear equation. In this assignment, it was used to predict house prices. The model performance was evaluated using MAE, MSE, and R² score. The scatter plot shows how close the predicted values are to the actual values.