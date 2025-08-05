# ISL to text

from flask import Flask, request, jsonify, render_template
import cv2
import numpy as np
import tensorflow as tf
import joblib
import os

app = Flask(__name__)

# Load the trained model and label encoder
model_path = r"D:\ISL Project\model\mobilenet_model.h5"
label_encoder_path = r"D:\ISL Project\model\label_encoder.pkl"

mobilenet_model = tf.keras.models.load_model(model_path)
label_encoder = joblib.load(label_encoder_path)

# Preprocess image for MobileNet
def preprocess_image(image):
    image = cv2.resize(image, (128, 128))
    image = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
    image = image.astype("float32") / 255.0  # Normalize to [0, 1]
    return np.expand_dims(image, axis=0)  # Add batch dimension

@app.route('/')
def home():
    return render_template('index.html')  # Frontend HTML file

# Route for About page
@app.route('/about')
def about():
    return render_template('about.html')

# Route for Text-to-ISL page
@app.route('/text')
def text_to_isl():
    return render_template('text_To_ISL.html')

# Route for ISL-to-Text page
@app.route('/camera')
def isl_to_text():
    return render_template('ISL_To_Text.html')

@app.route('/predict', methods=['POST'])
def predict():
    # Receive the image frame from the frontend
    file = request.files['frame']
    frame = np.frombuffer(file.read(), np.uint8)
    image = cv2.imdecode(frame, cv2.IMREAD_COLOR)

    # Preprocess the image
    processed_image = preprocess_image(image)

    # Make prediction
    prediction = mobilenet_model.predict(processed_image)
    predicted_label = label_encoder.inverse_transform([np.argmax(prediction)])[0]
    confidence = np.max(prediction) * 100  # Convert confidence to percentage

    return jsonify({'prediction': predicted_label, 'confidence': f"{confidence:.2f}%"})


#text to ISL

# Base path to your ISL dataset folder (static/Signs.Pro)
base_path = os.path.join(app.static_folder, "Signs.Pro")  # Correct path to the static folder

# Function to get image paths for each character in the text
def get_image_paths(character):
    """Get image paths for a given character from the static/Signs.Pro folder."""
    letter_folder_path = os.path.join(base_path, character.lower())  # Path to the character folder

    # Check if the character folder exists
    if not os.path.exists(letter_folder_path):
        print(f"Folder for '{character}' not found at: {letter_folder_path}")
        return []

    # Get all .jpg files in the character's folder
    image_paths = [
        os.path.join("static", "Signs.Pro", character.lower(), image_name)
        for image_name in os.listdir(letter_folder_path) if image_name.endswith('.jpg')
    ]

    # Handle case where no images are found
    if not image_paths:
        print(f"No image files found for '{character}' in folder: {letter_folder_path}")

    return image_paths

@app.route('/text')
def index():
    """
    Render the main page of the application.
    """
    return render_template('text_To_ISL.html')  # Ensure your template is named 'index.html'

@app.errorhandler(404)
def not_found_error(error):
    """
    Handle 404 errors gracefully.
    """
    return jsonify({"error": "Route not found"}), 404

@app.route('/convert', methods=['POST'])
def convert_text_to_sign():
    user_input = request.json.get('text', '').strip()  # Get and clean the input text
    if not user_input:
        return jsonify({"error": "Invalid input. Please provide text to convert."}), 400

    images_per_word = []  # List to store image paths for each word

    # Split the input into words
    words = user_input.split()

    for word in words:
        word_images = []  # List to store images for the current word

        for char in word:
            if char.isalnum():  # Process only alphanumeric characters
                char_images = get_image_paths(char)  # Fetch images for the character
                if char_images:
                    word_images.append(char_images[0])  # Add the first image for the character
                else:
                    print(f"No images found for character: '{char}'")

        if word_images:
            images_per_word.append(word_images)

    # Handle case where no images are found for the input
    if not images_per_word:
        return jsonify({"error": "No sign language images found for the input text."}), 404

    return jsonify({"imagesPerWord": images_per_word})

if __name__ == "__main__":
    app.run(debug=True)  # Start Flask in debug mode for easier troubleshooting
