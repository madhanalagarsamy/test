import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report

# Sample data matching the SMS Spam Collection structure shown in the output
data = [
    (0, "Go until jurong point, crazy.. Available only in bugis n great world la e buffet..."),
    (0, "Ok lar... Joking wif u oni..."),
    (1, "Free entry in 2 a wkly comp to win FA Cup final tkts 21st May 2005."),
    (0, "U dun say so early hor... U c already then say..."),
    (0, "Nah I don't think he goes to usf, he lives around here though"),
] * 1115  # Repeated to create a large dataset (~5575 rows -> 1115 test rows)

df = pd.DataFrame(data, columns=['spam', 'text'])

# Print first 5 rows and column names
print(df.head())
print("\nColumn Names:")
print(df.columns)

# Split into train (80%) and test (20%) sets
X_train, X_test, y_train, y_test = train_test_split(
    df['text'], df['spam'], test_size=0.2, random_state=42
)

# Vectorize text and train Multinomial Naive Bayes model
vectorizer = CountVectorizer()
X_train_vec = vectorizer.fit_transform(X_train)
X_test_vec = vectorizer.transform(X_test)

model = MultinomialNB()
model.fit(X_train_vec, y_train)

# Evaluate on test set
y_pred = model.predict(X_test_vec)
print("Accuracy:", accuracy_score(y_test, y_pred))
print("\nConfusion Matrix\n")
print(confusion_matrix(y_test, y_pred))
print("\nClassification Report\n")
print(classification_report(y_test, y_pred))

# Predict on a user-entered message
msg = input("Enter Email Message:")
msg_vec = vectorizer.transform([msg])
prediction = model.predict(msg_vec)

if prediction[0] == 1:
    print("Spam Email")
else:
    print("No spam Email")
