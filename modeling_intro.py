import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split, GridSearchCV
from sklearn.linear_model import ElasticNet, ElasticNetCV
from sklearn.preprocessing import StandardScaler
from sklearn.datasets import make_regression
from sklearn.metrics import mean_squared_error

#Uploading the data
data = pd.read_csv('data.csv')

#splitting data into test and training data
X = df.drop(columns='Num_Players')
Y = df.drop['Num_Players']
X_train, X_test, Y_train, Y_test = train_test_split(X, y, test_size=0.5, random_state=0) - will figure this out

#scaling features to make ranges uniformed and balanced
scaler = StandardScaler()
X_trained_scaled = scaler.fit_transform(X_train)
X_test_scale = scaler.transform(X_test)

elastic_net = ElasticNet(random_state=42)

#Perform Elastic Net regression with cross-validation
# Set up a grid of `l1_ratio` values to test, including Lasso (1.0) and Ridge (0.0).
# The model will automatically find the best `alpha` for each `l1_ratio`.
l1_ratios = [0.1, 0.5, 0.7, 0.9, 0.95, 0.99, 1.0]
#Uses cross-validation to evaluate model's performance by splitting a dataset into multiple subsets, or folds, to test its ability to generalize new data

elastic_net_cv = ElasticNetCV(
    l1_ratio=l1_ratios,
    cv=10,  # 10-fold cross-validation
    random_state=42,
    n_jobs=-1  # Use all available CPU cores
)
elastic_net_cv.fit(X_train_scaled, y_train)

#evaluate model
r_squared_train = model.score(X_train_scaled, y_train)
r_squared_test = model.score(X_test_scaled, y_test)
print("Best alpha found by CV:", model.alpha_)
print("Best l1_ratio found by CV:", model.l1_ratio_)
print("R-squared on training data:", r_squared_train)
print("R-squared on testing data:", r_squared_test)

#plotting data 
coefficients = pd.Series(model.coef_, index=[f'Feature_{i}' for i in range(X.shape[1])])
important_coeffs = coefficients[coefficients != 0].sort_values(ascending=False)

plt.figure(figsize=(10, 6))
important_coeffs.plot(kind='bar', title='Elastic Net Coefficients (non-zero)')
plt.show()

print("\nNumber of features with non-zero coefficients:", len(important_coeffs))
print("Selected features (non-zero coefficients):")
print(important_coeffs)
