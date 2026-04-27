# 🎥 YouTube Virality Predictor

A **Flask + Machine Learning** web app that predicts whether a YouTube video is likely to go viral based on video features like video length, hashtags, title length, description length, and upload time.

## 🚀 Features

- Predicts if a YouTube video is **likely to go viral or not**
- Gives **helpful suggestions** to improve the chances of virality
- Clean and modern **Tailwind CSS UI**
- Built using **Python, Flask, and Scikit-Learn**


## 🛠️ Tech Stack

| Part | Technology Used |
|------|------------------|
| Frontend | HTML, Tailwind CSS |
| Backend | Flask (Python) |
| Machine Learning | Scikit-learn, Joblib, Pandas |
| Deployment (Future) | Render / Heroku / GCP |

## 📂 Project Structure

youtube-virality-predictor/
│
├─ app.py # Flask main app
├─ youtube_virality_model.joblib # Trained ML model
│
├─ templates/
│ └─ index.html # Frontend template (Tailwind CSS)
│
├─ static/
│ └─ style.css # Additional styling

## 🧠 How It Works

1. User enters video details (length, hashtags, description, etc.)
2. Flask sends the data to the ML model.
3. Model predicts if the video will go viral.
4. App shows the result + suggestions to improve virality chances.

## 💻 How to Run This Project Locally

1️⃣ Clone the repository
```bash
git clone https://github.com/Vasamsettitejasri/Youtube_Virality_Predictor.git
cd youtube-virality-predictor
```

2️⃣ Create a virtual environment (optional but recommended)
```bash
python -m venv venv
venv\Scripts\activate   # for Windows
# or
source venv/bin/activate  # for Mac/Linux
```

3️⃣ Install dependencies
```bash
pip install -r requirements.txt
```

4️⃣ Run the Flask app
```bash
python app.py
```

## Then open your browser and go to:
👉 http://127.0.0.1:5000/

## 🧩 Example Screenshot
https://github.com/Vasamsettitejasri/Youtube_Virality_Predictor/blob/main/screenshot.png


