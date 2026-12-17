import pandas as pd
from sklearn.preprocessing import StandardScaler
from sklearn.neighbors import KNeighborsClassifier
from sklearn.naive_bayes import GaussianNB

path = input("Enter weather dataset path: ")
df = pd.read_csv(path)

features = [
    'Temperature (C)',
    'Apparent Temperature (C)',
    'Humidity',
    'Wind Speed (km/h)',
    'Wind Bearing (degrees)',
    'Visibility (km)',
    'Pressure (millibars)'
]

X = df[features]
y = df['Summary']

# Scale features for KNN
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

# Train models
knn = KNeighborsClassifier(n_neighbors=5)
knn.fit(X_scaled, y)

nb = GaussianNB()
nb.fit(X, y)

# User input
temp = float(input("Enter Temperature (C): "))
app_temp = float(input("Enter Apparent Temperature (C): "))
humidity = float(input("Enter Humidity: "))
wind_speed = float(input("Enter Wind Speed (km/h): "))
wind_bearing = float(input("Enter Wind Bearing (degrees): "))
visibility = float(input("Enter Visibility (km): "))
pressure = float(input("Enter Pressure (millibars): "))

new_weather = pd.DataFrame([[
    temp, app_temp, humidity, wind_speed, wind_bearing, visibility, pressure
]], columns=features)

# KNN prediction
new_weather_scaled = scaler.transform(new_weather)
knn_result = knn.predict(new_weather_scaled)[0]

# Naive Bayes prediction
nb_result = nb.predict(new_weather)[0]

# Display only results
print("\nKNN Result :", knn_result)
print("Naive Bayes Result:", nb_result)
