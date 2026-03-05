# 🚀 Project Overview

Wine quality prediction is an important problem in the **food and beverage industry**. By analyzing the chemical composition of wine, machine learning models can classify wines into **high quality** or **low quality** categories.

This project demonstrates a **complete end-to-end Machine Learning pipeline**, including:

* Data preprocessing
* Exploratory Data Analysis (EDA)
* Model training
* Model evaluation
* Model serialization
* Prediction pipeline
* Streamlit web application

---

# 📊 Dataset Information

Dataset: **Wine Quality Dataset (Red Wine)**
Source: **UCI Machine Learning Repository**

### Dataset Characteristics

| Property        | Value                         |
| --------------- | ----------------------------- |
| Total Samples   | 1599                          |
| Features        | 11 physicochemical attributes |
| Target Variable | Wine Quality Score            |

---

## 🔬 Input Features

The dataset contains the following chemical attributes:

* Fixed Acidity
* Volatile Acidity
* Citric Acid
* Residual Sugar
* Chlorides
* Free Sulfur Dioxide
* Total Sulfur Dioxide
* Density
* pH
* Sulphates
* Alcohol

---

## 🎯 Target Variable

The original **quality score** is converted into a **binary classification problem**:

```
quality >= 7  →  Good Quality Wine 🍷
quality < 7   →  Bad Quality Wine ❌
```

---

# 🧠 Machine Learning Model

### Algorithm Used

**Random Forest Classifier**

Random Forest was selected because it:

* Handles **non-linear relationships** effectively
* Reduces **overfitting**
* Performs well on **structured/tabular data**
* Requires **minimal preprocessing**

---

## 📈 Model Performance

| Metric            | Score |
| ----------------- | ----- |
| Training Accuracy | ~95%  |
| Testing Accuracy  | ~88%  |

*(Note: Accuracy may slightly vary due to random train-test splits.)*

---

# 📁 Project Structure

```
wine-quality-prediction-ml
│
├── dataset
│   └── winequality-red.csv
│
├── models
│   └── model.pkl
│
├── notebook
│   └── Wine_Quality_Prediction.ipynb
│
├── src
│   ├── train_model.py
│   ├── predict.py
│   └── app.py
│
├── screenshots
│
├── .gitignore
├── requirements.txt
└── README.md
```

---

# ⚙️ Installation & Setup

## 1️⃣ Clone the Repository

```bash
git clone https://github.com/meetgupta2274-code/Wine-Quality-Prediction-ML.git
cd wine-quality-prediction-ml
```

---

## 2️⃣ Create Virtual Environment

```bash
python -m venv myenv
```

### Activate the Environment

**Windows**

```bash
myenv\Scripts\activate
```

**Mac / Linux**

```bash
source myenv/bin/activate
```

---

## 3️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

---

# 🏋️ Train the Model

Run the training script:

```bash
python src/train_model.py
```

This will:

* Train the **Random Forest model**
* Save the trained model in:

```
models/model.pkl
```

---

# 🔮 Run Prediction Script

To test the prediction pipeline:

```bash
python src/predict.py
```

---

# 🌐 Run the Web Application

Start the Streamlit application:

```bash
streamlit run src/app.py
```

Then open in your browser:

```
http://localhost:8501
```

---

# 🖥️ Streamlit Web App

The Streamlit application provides an **interactive interface** where users can:

* Enter wine chemical attributes
* Predict wine quality
* Get instant classification results

### Example Output

```
Good Quality Wine 🍷
```

or

```
Bad Quality Wine ❌
```

---

# 📦 Requirements

Main libraries used in this project:

* Python
* NumPy
* Pandas
* Scikit-Learn
* Streamlit
* Matplotlib
* Seaborn

Install all dependencies using:

```bash
pip install -r requirements.txt
```

---

# 🔮 Future Improvements

Possible enhancements for the project:

* Hyperparameter tuning
* Model comparison (XGBoost, LightGBM)
* Model explainability using **SHAP**
* Docker containerization
* CI/CD pipeline integration
* Cloud deployment

---

# ☁️ Deployment Options

This project can be deployed using:

* **Streamlit Cloud**
* **HuggingFace Spaces**
* **AWS**
* **Render**
* **Docker**

---

# 👨‍💻 Author

**Meet Gupta**

🎓 B.Tech Artificial Intelligence & Machine Learning
🎓 Honors in Data Science
