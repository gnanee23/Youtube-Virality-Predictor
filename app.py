from flask import Flask, render_template, request
import joblib
import pandas as pd
import numpy as np
import os

app = Flask(__name__)

# load model (ensure the file name matches)
MODEL_PATH = "youtube_virality_model.joblib"
if not os.path.exists(MODEL_PATH):
    raise FileNotFoundError(f"Model file not found: {MODEL_PATH}")

model = joblib.load(MODEL_PATH)

def generate_suggestions(user_input):
    suggestions = []
    if user_input["video_length"] < 15:
        suggestions.append("Try making your video at least 20 seconds long for better engagement.")
    elif user_input["video_length"] > 120:
        suggestions.append("Your video is quite long; try keeping it within 20–120 seconds for better retention.")
    if user_input["hashtags"] < 3:
        suggestions.append("Add more hashtags (at least 3) to increase visibility.")
    if user_input["description_length"] < 20:
        suggestions.append("Increase description length (20+ words) to give more context.")
    if user_input["title_length"] < 10:
        suggestions.append("Make your title longer (10–60 characters) for clarity.")
    if user_input["upload_time"] < 6 or user_input["upload_time"] > 22:
        suggestions.append("Upload between 6 AM and 10 PM for better audience reach.")
    return suggestions

@app.route("/", methods=["GET"])
def home():
    return render_template("index.html")

@app.route("/predict", methods=["POST"])
def predict():
    try:
        # Collect form values (safe casts)
        video_length = int(request.form.get("video_length", 0))
        hashtags = int(request.form.get("hashtags", 0))
        description_length = int(request.form.get("description_length", 0))
        title_length = int(request.form.get("title_length", 0))
        upload_time = int(request.form.get("upload_time", 0))
        category = int(request.form.get("category", 0))

        user_input = {
            "video_length": video_length,
            "hashtags": hashtags,
            "description_length": description_length,
            "title_length": title_length,
            "upload_time": upload_time,
            "category": category
        }

        # Build DataFrame exactly the way your model expects.
        # IMPORTANT: make sure the column names & order match the features used during training.
        input_df = pd.DataFrame([user_input])

        # Try to obtain probability if model supports it
        probability = None
        label = None
        if hasattr(model, "predict_proba"):
            try:
                probability = model.predict_proba(input_df)[:, 1][0]
                label = int(probability >= 0.5)
            except Exception:
                # fallback to predict if predict_proba fails
                label = int(model.predict(input_df)[0])
        else:
            label = int(model.predict(input_df)[0])

        result = "Your video is likely to go viral!" if label == 1 else "Your video is unlikely to go viral."
        suggestions = generate_suggestions(user_input)

        return render_template("index.html", result=result, suggestions=suggestions, probability=probability)

    except Exception as e:
        # Show error on the page for debugging (remove for production)
        return render_template("index.html", result=f"Error: {str(e)}", suggestions=[], probability=None)

if __name__ == "__main__":
    app.run(debug=True)
