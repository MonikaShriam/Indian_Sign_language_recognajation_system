import tensorflow as tf
from tensorflow.keras.applications import MobileNet
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Dense, Flatten, Dropout, GlobalAveragePooling2D
from tensorflow.keras.preprocessing.image import ImageDataGenerator
from sklearn.preprocessing import LabelEncoder
import joblib
import os

# Paths
data_dir = r"D:\ISL Project\dataset" # path to the dayaset file 
model_path = r"D:\ISL Project\model\mobilenet_model.h5" # path where these models to be saved
label_encoder_path = r"D:\ISL Project\model\label_encoder.pkl"  

# Preprocessing and Augmentation
image_size = (128, 128)  # MobileNet input size
batch_size = 32

datagen = ImageDataGenerator(
    rescale=1.0 / 255,
    validation_split=0.2,  # Split dataset into training and validation
    rotation_range=20,
    width_shift_range=0.2,
    height_shift_range=0.2,
    shear_range=0.2,
    zoom_range=0.2,
    horizontal_flip=True
)

train_generator = datagen.flow_from_directory(
    data_dir,
    target_size=image_size,
    batch_size=batch_size,
    class_mode="categorical",
    subset="training"
)

validation_generator = datagen.flow_from_directory(
    data_dir,
    target_size=image_size,
    batch_size=batch_size,
    class_mode="categorical",
    subset="validation"
)

# Encode Labels
label_encoder = LabelEncoder()
label_encoder.fit(list(train_generator.class_indices.keys()))
joblib.dump(label_encoder, label_encoder_path)

# Load Pretrained MobileNet
base_model = MobileNet(weights="imagenet", include_top=False, input_shape=(128, 128, 3))

# Freeze Base Layers
base_model.trainable = False

# Add Custom Classification Head
model = Sequential([
    base_model,
    GlobalAveragePooling2D(),
    Dropout(0.5),
    Dense(len(train_generator.class_indices), activation="softmax")
])

# Compile the Model
model.compile(
    optimizer=tf.keras.optimizers.Adam(),
    loss="categorical_crossentropy",
    metrics=["accuracy"]
)

# Train the Model
model.fit(
    train_generator,
    validation_data=validation_generator,
    epochs=10,
    verbose=1
)

# Save the Model
model.save(model_path)
print("MobileNet model saved.")
