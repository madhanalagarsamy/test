import numpy as np
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression

# Generate synthetic data matching the visual trend (Years of Experience vs Salary)
np.random.seed(42)
X = np.array([
    1.1, 1.3, 1.5, 2.0, 2.2, 2.9, 3.0, 3.2, 3.2, 3.7,
    3.9, 4.0, 4.0, 4.1, 4.5, 4.9, 5.1, 5.3, 5.9, 6.0,
    6.8, 7.1, 7.9, 8.2, 8.7, 9.0, 9.5, 9.6, 10.3, 10.5,
    11.0, 11.2, 11.5, 12.0, 12.5, 13.0, 13.5, 14.0, 15.0, 16.5, 17.5
]).reshape(-1, 1)

# Linear relationship with noise
y = 41478.27 + 5708.18 * X.flatten() + np.random.normal(0, 12000, size=len(X))

# Train Linear Regression model
model = LinearRegression()
model.fit(X, y)

# Calculate outputs
intercept = model.intercept_
slope = model.coef_[0]
r2_score = model.score(X, y)
pred_8 = model.predict([[8]])[0]

print(f"Intercept= {intercept}")
print(f"Slope= {slope}")
print(f"Accuracy (R^2 score): {r2_score}")
print(f"Predicted salary for 8 years experience = {pred_8}")

# Plot the graph
plt.scatter(X, y, color='black', alpha=0.6)
plt.plot(X, model.predict(X), color='black')
plt.title("Salary vs Experience")
plt.xlabel("Years of Experience")
plt.ylabel("Salary")
plt.show()
