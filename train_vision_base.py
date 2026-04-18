import tensorflow as tf
from tensorflow.keras import layers, models
import os

# 1. Setup the Model (Transfer Learning)
def create_vision_model():
    # Use MobileNetV2 as the base (pre-trained on ImageNet)
    base_model = tf.keras.applications.MobileNetV2(
        input_shape=(224, 224, 3), 
        include_top=False, 
        weights='imagenet'
    )
    base_model.trainable = False  # Freeze the base

    model = models.Sequential([
        base_model,
        layers.GlobalAveragePooling2D(),
        layers.Dense(128, activation='relu'),
        layers.Dropout(0.2),
        layers.Dense(3, activation='softmax')
    ])

    model.compile(optimizer='adam', loss='categorical_crossentropy', metrics=['accuracy'])
    
    # THIS is the crucial line that hands the model back to be saved!
    return model

# 2. Save a "Placeholder" Model
model = create_vision_model()
save_path = os.path.join("ai_server", "models", "medical_vision_v1.h5")

# Create directory if it doesn't exist
os.makedirs(os.path.dirname(save_path), exist_ok=True)

# 3. Save it
model.save(save_path)
print(f"✅ Success! Model created and saved to: {save_path}")