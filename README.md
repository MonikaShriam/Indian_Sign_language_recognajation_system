# Indian_Sign_language_recognajation_system
This project demonstrates the application of AI in accessibility technology, especially for the deaf and hard-of-hearing community. It shows how machine learning models can be deployed in real-world web environments, combining frontend/backend skills and computer vision.

# Indian Sign Language (ISL) Recognition Web Application

This project is developed as part of **MCA First Semester** coursework.  
It is a web-based system to recognize Indian Sign Language gestures using a pre-trained MobileNet deep learning model integrated into a Flask application.

---

## 🎯 Project Objectives

- Recognize hand gestures corresponding to ISL alphabets or words.
- Provide a web interface to capture hand gesture images.
- Display the predicted sign on the web page.
- Demonstrate end-to-end integration of:
  - Deep Learning model (TensorFlow + MobileNet)
  - Image preprocessing (OpenCV)
  - Flask API backend
  - HTML templates frontend

---

## 🛠️ Technologies Used

- **Python 3**
- **TensorFlow**
- **OpenCV**
- **Flask**
- **NumPy**
- **Joblib** (for loading label encoder)
- **HTML / CSS / JavaScript**

---


## 📂 Project Structure

ISL Project/
│
├── app.py # Flask app main file
├── requirements.txt # Dependencies list
│
├── model/
│ ├── mobilenet_model.h5 # Trained MobileNet model
│ └── label_encoder.pkl # Label encoder
│
├── templates/
│ ├── index.html
│ ├── about.html
│ ├── ISL_To_Text.html
│ └── text_To_ISL.html
│
├── static/
│ ├── css/
│ ├── images/
│ └── js/
│
└── dataset


---

## 🚀 How to Run the Project

### 1️⃣ Create and Activate a Virtual Environment

```bash
python -m venv venv
.\venv\Scripts\activate    # On Windows

pip install -r requirements.txt

python app.py


## ✍️ Author

This project was developed by Monika Shriram as part of the MCA First Semester practical submission.

---

## 📃 License

This project is for educational purposes only.

## 📂 Project Structure
