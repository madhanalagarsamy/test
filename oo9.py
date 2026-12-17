import numpy as np
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Conv2D, MaxPooling2D, Flatten, Dense
from tensorflow.keras.preprocessing.image import ImageDataGenerator
from sklearn.metrics import classification_report

# Dataset paths (replace with your actual folders containing 'healthy' and 'rust' subfolders)
train_dir = input("Enter TRAIN folder path: ").strip()
test_dir = input("Enter TEST folder path: ").strip()

# Preprocess images
datagen = ImageDataGenerator(rescale=1./255)
train_gen = datagen.flow_from_directory(
    train_dir, target_size=(64, 64), batch_size=32, class_mode='binary'
)
test_gen = datagen.flow_from_directory(
    test_dir, target_size=(64, 64), batch_size=32, class_mode='binary', shuffle=False
)

# Build CNN model
model = Sequential([
    Conv2D(16, (3, 3), activation='relu', input_shape=(64, 64, 3)),
    MaxPooling2D(2, 2),
    Conv2D(32, (3, 3), activation='relu'),
    MaxPooling2D(2, 2),
    Flatten(),
    Dense(64, activation='relu'),
    Dense(1, activation='sigmoid')
])

model.compile(optimizer='adam', loss='binary_crossentropy', metrics=['accuracy'])

# Train the CNN
history = model.fit(train_gen, epochs=10, verbose=0)
train_acc = history.history['accuracy'][-1] * 100
train_loss = history.history['loss'][-1]

print("\n" + "-" * 40)
print("TRAINING RESULTS")
print("-" * 40)
print(f"Training Accuracy: {train_acc:.1f} %")
print(f"Training Loss: {train_loss:.4f}")

print("\nTESTING CNN")

# Evaluate on test set
test_loss, test_acc = model.evaluate(test_gen, verbose=0)
print("\nTEST RESULTS")
print("-" * 40)
print(f"Test Accuracy: {test_acc * 100:.2f} %")
print(f"Test Loss: {test_loss:.4f}")

# Classification report
y_true = test_gen.classes
y_pred = (model.predict(test_gen, verbose=0) > 0.5).astype(int).flatten()
class_names = list(test_gen.class_indices.keys())
report = classification_report(y_true, y_pred, target_names=class_names, output_dict=True)

print("\nCLASSIFICATION REPORT")
print("-" * 40)
for cls in class_names:
    print(f"\nClass: {cls}")
    print(f"Precision: {report[cls]['precision']:.4f}")
    print(f"Recall: {report[cls]['recall']:.4f}")
    print(f"F1-Score: {report[cls]['f1-score']:.4f}")
    print(f"Support: {int(report[cls]['support'])}")

print("\n" + "=" * 40)
print("OVERALL PERFORMANCE:")
print(f"Accuracy: {test_acc * 100:.2f} %")
print("=" * 40)
