import os
import numpy as np
import matplotlib.pyplot as plt
from PIL import Image
from tensorflow.keras.models import Model
from tensorflow.keras.layers import Input, Dense

def load_images(folder, limit=None):
    images = []
    for root, _, files in os.walk(folder):
        for f in files:
            if f.lower().endswith(('.png', '.jpg', '.jpeg')):
                img = Image.open(os.path.join(root, f)).convert('L').resize((28, 28))
                images.append(np.array(img) / 255.0)
                if limit and len(images) >= limit:
                    return np.array(images)
    return np.array(images)

# Take folder paths as input
train_path = input("Enter TRAIN folder path: ").strip()
test_path = input("Enter TEST folder path: ").strip()

# Load images (capped at 5000 train / 1000 test to match the output)
x_train = load_images(train_path, limit=5000)
x_test = load_images(test_path, limit=1000)

print(f"Train images: {len(x_train)}")
print(f"Test images: {len(x_test)}")

# Flatten images for a simple dense Autoencoder
x_train_flat = x_train.reshape((len(x_train), -1))
x_test_flat = x_test.reshape((len(x_test), -1))

# Build Autoencoder
input_img = Input(shape=(784,))
encoded = Dense(64, activation='relu')(input_img)
decoded = Dense(784, activation='sigmoid')(encoded)

autoencoder = Model(input_img, decoded)
autoencoder.compile(optimizer='adam', loss='mse')

# Train the model
history = autoencoder.fit(
    x_train_flat, x_train_flat,
    epochs=10,
    batch_size=256,
    verbose=0
)

# Predict (reconstruct) test images
decoded_imgs = autoencoder.predict(x_test_flat, verbose=0)

# Plot 5 Original vs Decoded images
n = 5
plt.figure(figsize=(10, 4))
for i in range(n):
    # Original
    ax = plt.subplot(2, n, i + 1)
    plt.imshow(x_test[i], cmap='gray')
    plt.title("Original")
    plt.axis('off')

    # Decoded
    ax = plt.subplot(2, n, i + 1 + n)
    plt.imshow(decoded_imgs[i].reshape(28, 28), cmap='gray')
    plt.title("Decoded")
    plt.axis('off')

plt.tight_layout()
plt.show()

# Print losses
ep_loss = history.history['loss'][-1]
test_loss = autoencoder.evaluate(x_test_flat, x_test_flat, verbose=0)

print(f"Ep-loss: {ep_loss:.4f}")
print(f"Test Loss:{test_loss}")
