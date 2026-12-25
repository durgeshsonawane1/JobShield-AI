from src.risk_rules import analyze_risk_indicators
from flask import Flask, render_template, request
from pathlib import Path
import joblib
import json

from src.preprocessing import prepare_job_text


# Project paths
PROJECT_DIR = Path(__file__).resolve().parent

MODEL_PATH = (
    PROJECT_DIR / "models" /
    "jobshield_final_model.joblib"
)

CONFIG_PATH = (
    PROJECT_DIR / "reports" /
    "final_model_config.json"
)


# Load trained model
if not MODEL_PATH.exists():
    raise FileNotFoundError(
        f"Model not found: {MODEL_PATH}"
    )

model = joblib.load(MODEL_PATH)


# Load model configuration
if not CONFIG_PATH.exists():
    raise FileNotFoundError(
        f"Configuration not found: {CONFIG_PATH}"
    )

with open(CONFIG_PATH, "r") as file:
    model_config = json.load(file)

THRESHOLD = float(model_config["threshold"])


# Initialise Flask
app = Flask(
    __name__,
    template_folder="app/templates",
    static_folder="app/static"
)


@app.route("/", methods=["GET", "POST"])
def home():

    result = None
    error = None

    if request.method == "POST":

        title = request.form.get("title", "")
        company_profile = request.form.get(
            "company_profile", ""
        )
        description = request.form.get(
            "description", ""
        )
        requirements = request.form.get(
            "requirements", ""
        )
        benefits = request.form.get(
            "benefits", ""
        )

        if not any([
            title.strip(),
            company_profile.strip(),
            description.strip(),
            requirements.strip(),
            benefits.strip()
        ]):
            error = "Please enter some job advertisement details."

        else:

            # Prepare input text
            job_text = prepare_job_text(
                title,
                company_profile,
                description,
                requirements,
                benefits
            )

            # Combine original text for rule-based analysis
            raw_job_text = " ".join([
                title,
                company_profile,
                description,
                requirements,
                benefits
            ])
            
            # Identify suspicious indicators
            risk_indicators = analyze_risk_indicators(
                raw_job_text
            )

            # Generate probability
            fraud_probability = float(
                model.predict_proba([job_text])[0][1]
            )

            # Apply selected threshold
            prediction = int(
                fraud_probability >= THRESHOLD
            )

            if prediction == 1:
                status = "Potentially Fraudulent"
            else:
                status = "Likely Genuine"

            result = {
                
                "status": status,

                "prediction": prediction,
            
                "fraud_probability": round(
                    fraud_probability * 100, 2
                ),
            
                "threshold": THRESHOLD * 100,
            
                "risk_indicators": risk_indicators,
            
                "indicator_count": len(risk_indicators),
            
                "job_title": title
            }

    return render_template(
        "index.html",
        result=result,
        error=error
    )


@app.route("/health")
def health():

    return {
        "status": "healthy",
        "model": "Calibrated Linear SVM",
        "threshold": THRESHOLD
    }


if __name__ == "__main__":

    app.run(
        host="127.0.0.1",
        port=5000,
        debug=True
    )
