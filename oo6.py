import pandas as pd
from sklearn.preprocessing import LabelEncoder
from sklearn.tree import DecisionTreeClassifier

path = input("Enter the CSV file path: ")
df = pd.read_csv(path)

print("\nCSV file loaded successfully")
print("Number of records:", len(df))

# Encode categorical columns
le_month = LabelEncoder()
le_state = LabelEncoder()
le_cat = LabelEncoder()
le_type = LabelEncoder()
le_class = LabelEncoder()

X = pd.DataFrame({
    'Year': df['Year'],
    'Month_Name': le_month.fit_transform(df['Month_Name'].astype(str).str.lower()),
    'State': le_state.fit_transform(df['State'].astype(str).str.lower()),
    'Vehicle_Category': le_cat.fit_transform(df['Vehicle_Category'].astype(str).str.lower()),
    'Vehicle_Type': le_type.fit_transform(df['Vehicle_Type'].astype(str).str.lower()),
    'EV_Sales_Quantity': df['EV_Sales_Quantity']
})
y = le_class.fit_transform(df['Vehicle_Class'].astype(str).str.lower())

# Train Decision Tree model
model = DecisionTreeClassifier(random_state=42)
model.fit(X, y)

print("\nDecision Tree model trained successfully!!")

print("\n" + "-" * 40)
print("ENTER VEHICLE DETAILS")
print("-" * 40)

year = int(input("Enter Year: "))
month = input("Enter Month Name: ").strip().lower()
state = input("Enter State: ").strip().lower()
category = input("Enter Vehicle Category: ").strip().lower()
v_type = input("Enter Vehicle Type: ").strip().lower()
ev_sales = int(input("Enter EV Sales Quantity: "))

sample = pd.DataFrame([[
    year,
    le_month.transform([month])[0],
    le_state.transform([state])[0],
    le_cat.transform([category])[0],
    le_type.transform([v_type])[0],
    ev_sales
]], columns=X.columns)

pred = model.predict(sample)
result = le_class.inverse_transform(pred)[0]

print("\n" + "-" * 40)
print("VEHICLE CLASSIFICATION RESULT")
print("-" * 40)
print("Predicted Vehicle Class:", result)
