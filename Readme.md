# 📱 Mobile Price Prediction Using Machine Learning

## 📌 Project Overview

The Mobile Price Prediction project uses Machine Learning algorithms to predict the price range of mobile phones based on their technical specifications.

The project compares three classification algorithms and uses Logistic Regression as the final prediction model.

## 🎯 Project Objectives

- Predict mobile phone price categories.
- Analyze mobile specifications.
- Compare different Machine Learning algorithms.
- Evaluate model performance using classification metrics.
- Develop an interactive web application using Streamlit.

## 🛠️ Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Scikit-learn
- Streamlit
- Joblib

## 🤖 Machine Learning Algorithms

Three algorithms were implemented and compared:

1. Logistic Regression
2. Decision Tree
3. K-Nearest Neighbors (KNN)

## 📊 Model Performance

| Model | Accuracy |
|---|---:|
| Logistic Regression | 96.5% |
| Decision Tree | 83% |
| KNN | 50% |

**Best Model:** Logistic Regression

## 📈 Classification Report

Logistic Regression achieved the following results:

| Metric | Score |
|---|---:|
| Accuracy | 96% |
| Precision (Macro Avg) | 97% |
| Recall (Macro Avg) | 96% |
| F1-score (Macro Avg) | 96% |

## 📱 Features Used

The model uses 20 mobile phone specifications, including:

- Battery Power
- Bluetooth
- Clock Speed
- Dual SIM
- Front Camera
- 4G Support
- Internal Memory
- Mobile Depth
- Mobile Weight
- Number of Cores
- Primary Camera
- Pixel Height
- Pixel Width
- RAM
- Screen Height
- Screen Width
- Talk Time
- 3G Support
- Touch Screen
- WiFi

## 🌐 Web Application

An interactive web application was developed using Streamlit.

Users can:
- Enter mobile phone specifications.
- Predict mobile price categories.
- View prediction results instantly.

## 📸 Screenshots

### Home Page
![Home Page](screenshots/home_page.png)

### Mobile Specifications
![Input Page](screenshots/input_page.png)

### Prediction Result
![Prediction Result](screenshots/prediction_result.png)

## 💰 Prediction Categories

| Class | Price Category |
|---|---|
| 0 | Low Cost |
| 1 | Medium Cost |
| 2 | High Cost |
| 3 | Very High Cost |

## 📂 Project Structure

```text
Mobile_Price_Prediction/
│
├── app.py
├── mobile_price_model.pkl
├── requirements.txt
├── README.md
│
└── screenshots/
```

## ⚙️ Installation and Execution

**Step 1: Clone the repository**

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

**Step 2: Navigate to the project folder**

```bash
cd Mobile_Price_Prediction
```

**Step 3: Install dependencies**

```bash
pip install -r requirements.txt
```

**Step 4: Run the application**

```bash
python -m streamlit run app.py
```

## 🏁 Conclusion

This project demonstrates how Machine Learning can be used to classify mobile phones into different price categories based on their specifications.

Among the three algorithms evaluated, Logistic Regression achieved the highest accuracy of 96.5%.

The project also demonstrates the integration of a trained Machine Learning model with a Streamlit web application.

## 👩‍💻 Project Type

Machine Learning | Classification | Python | Streamlit
