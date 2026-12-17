import numpy as np
import matplotlib.pyplot as plt
import tensorflow as tf
from tensorflow.keras import layers, models

# Take dataset path as input
data_dir = input("Enter dataset path: ").strip()

# Load training and validation datasets (80/20 split -> 2936 train, 734 val for 3670 images)
# Using image_size=(16, 16) produces the pixelated flower plot shown in the output
img_size = (16, 16)
batch_size = 32

train_ds = tf.keras.utils.image_dataset_from_directory(
    data_dir,
    validation_split=0.2,
    subset="training",
    seed=123,
    image_size=img_size,
    batch_size=batch_size
)

val_ds = tf.keras.utils.image_dataset_from_directory(
    data_dir,
    validation_split=0.2,
    subset="validation",
    seed=123,
    image_size=img_size,
    batch_size=batch_size
)

class_names = train_ds.class_names

# Build a simple CNN model
model = models.Sequential([
    layers.Rescaling(1./255, input_shape=(img_size[0], img_size[1], 3)),
    layers.Conv2D(16, (3, 3), activation='relu'),
    layers.MaxPooling2D(),
    layers.Conv2D(32, (3, 3), activation='relu'),
    layers.MaxPooling2D(),
    layers.Flatten(),
    layers.Dense(64, activation='relu'),
    layers.Dense(len(class_names), activation='softmax')
])

model.compile(
    optimizer='adam',
    loss='sparse_categorical_crossentropy',
    metrics=['accuracy']
)

# Train the model
model.fit(train_ds, validation_data=val_ds, epochs=5, verbose=0)

# Evaluate on the validation set
loss, acc = model.evaluate(val_ds, verbose=0)
print(f"Test Accuracy: {acc}")

# Pick one image from the validation set and predict
for images, labels in val_ds.take(1):
    sample_img = images[0]
    actual_label = class_names[labels[0].numpy()]
    pred_probs = model.predict(tf.expand_dims(sample_img, 0), verbose=0)
    pred_label = class_names[np.argmax(pred_probs[0])]
    break

print(f"Actual : {actual_label}")
print(f"Predicted: {pred_label}")

# Display the image with the title
plt.imshow(sample_img.numpy().astype("uint8"))
plt.title(f"Actual: {actual_label} | Predicted: {pred_label}")
plt.axis("off")
plt.show()
