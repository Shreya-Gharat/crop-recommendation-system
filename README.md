# 🌾 Crop Advisor

A machine learning web app that recommends the best crop to grow based on soil nutrients and weather conditions — deployed on AWS EC2.

## 🚀 Live Demo

[http://YOUR_EC2_PUBLIC_IP:8501](http://YOUR_EC2_PUBLIC_IP:8501)

---

## 💡 Problem Statement

Farmers often grow the wrong crop for their soil and climate, leading to poor yields and financial loss. This app uses real soil and weather data to recommend the most suitable crop — and explains _why_ — so farmers can make informed decisions before sowing season.

---

## ✨ Features

### 🧪 Soil + Weather Input

Enter your soil's Nitrogen, Phosphorus, Potassium, pH, rainfall, temperature and humidity values manually.

### 🤖 ML Prediction

A Random Forest model trained on 2,200+ samples predicts the best crop out of 22 options with ~99% accuracy.

### 📊 Why This Crop?

The app explains the recommendation in plain language — showing which soil and weather parameters matched the ideal conditions for the predicted crop.

---

## 🛠️ Tech Stack

- **Python**
- **Scikit-learn** — Random Forest Classifier
- **Streamlit** — Web interface
- **Pandas** — Data processing
- **AWS EC2** — Cloud deployment
- **Dataset** — [Crop Recommendation Dataset by Atharva Ingle (Kaggle)](https://www.kaggle.com/datasets/atharvaingle/crop-recommendation-dataset)

---

## 📦 Setup & Run Locally

```bash
# 1. Clone the repo
git clone https://github.com/your-username/crop-advisor
cd crop-advisor

# 2. Install dependencies
pip install -r requirements.txt

# 3. Download dataset from Kaggle
# Place Crop_recommendation.csv in the project folder

# 4. Run the notebook to train the model
# Open crop_recommendation.ipynb and run all cells
# This generates crop_model.pkl

# 5. Run the app
python -m streamlit run app.py
```

---

## 📁 Project Structure

```
crop-advisor/
│
├── app.py                        # Main Streamlit application
├── crop_recommendation.ipynb     # EDA + model training notebook
├── crop_model.pkl                # Saved trained model (generated after running notebook)
├── Crop_recommendation.csv       # Dataset (download from Kaggle)
├── requirements.txt
└── README.md
```

---

## ☁️ Deployment on AWS EC2

```bash
# 1. Launch Ubuntu t2.micro instance on AWS EC2
# 2. Add inbound rule for port 8501 in Security Group

# 3. SSH into your instance
ssh -i "crop-key.pem" ubuntu@YOUR_EC2_PUBLIC_IP

# 4. Upload project files
scp -i "crop-key.pem" -r ./crop-advisor ubuntu@YOUR_EC2_PUBLIC_IP:~/

# 5. Install dependencies and run
cd crop-advisor
pip3 install -r requirements.txt
python3 -m streamlit run app.py --server.port 8501 --server.address 0.0.0.0
```

App is then accessible at `http://YOUR_EC2_PUBLIC_IP:8501`

---

## 🌍 Real-World Impact

India has 600 million+ farmers. Wrong crop selection leads to wasted resources, poor yields, and income loss. This tool provides actionable, data-driven guidance accessible to anyone with a browser.

---

## 👤 Author

Built by [Your Name] | [LinkedIn](https://linkedin.com) | [GitHub](https://github.com)
