# JobShield AI – Fake Job and Recruitment Scam Detector

## Live Website

**Try JobShield AI:** https://jobshield-ai-1yik.onrender.com

**GitHub Repository:** https://github.com/durgeshsonawane1/JobShield-AI

## About the Project

JobShield AI is a machine learning-based website designed to analyse job advertisements and identify potentially fraudulent recruitment posts.

It uses Natural Language Processing (NLP), TF-IDF feature extraction, and a Calibrated Linear Support Vector Machine (SVM) model to estimate the probability of job advertisement fraud.

The website also uses rule-based checks to identify suspicious recruitment patterns and display warning indicators.

## Key Features

- Machine learning-based fraud prediction
- Fraud probability estimation
- Classification threshold of 0.25
- Rule-based suspicious indicator detection
- Detection of suspicious recruitment practices
- User-friendly and responsive website interface
- Real-time job advertisement analysis

## Technologies Used

- Python
- Flask
- Scikit-learn
- Pandas
- NumPy
- Natural Language Processing (NLP)
- TF-IDF Vectorization
- Calibrated Linear SVM
- Joblib
- HTML
- CSS
- JavaScript
- Git and GitHub
- Render (Deployment)

## Model Evaluation

The final model was evaluated using a held-out test dataset.

| Metric | Score |
|---|---:|
| Accuracy | 99.03% |
| Precision | 90.00% |
| Recall | 90.00% |
| F1 Score | 90.00% |
| ROC-AUC | 99.03% |
| Average Precision | 95.34% |
| Brier Score | 0.0071 |

**Selected Model:** Calibrated Linear SVM

**Classification Threshold:** 0.25

## Live Testing Results

The deployed website was tested using genuine and deliberately fraudulent sample job advertisements.

| Test | Result |
|---|---|
| Genuine Job Advertisement | Likely Genuine |
| Fraudulent Job Advertisement | Potentially Fraudulent |
| Genuine Sample Fraud Probability | 1.94% |
| Fraudulent Sample Fraud Probability | 46.76% |
| Classification Threshold | 25.00% |

### Suspicious Indicators Detected

The fraudulent sample advertisement triggered five warning indicators:

1. Upfront Payment Request
2. Unrealistic Salary Promise
3. Guaranteed Employment
4. Unusually Easy Hiring
5. Urgent Hiring Pressure

## Project Structure

```text
JobShield-AI/
│
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── app/
│   ├── templates/
│   └── static/
│       ├── css/
│       ├── js/
│       └── images/
│
├── src/
│   ├── preprocessing.py
│   └── risk_rules.py
│
├── models/
│   └── jobshield_final_model.joblib
│
├── reports/
│   ├── final_model_config.json
│   ├── eda_summary.json
│   └── model_comparison.csv
│
├── notebooks/
│
└── data/
```

## Installation and Local Setup

1. Clone the GitHub repository:

```bash
git clone https://github.com/durgeshsonawane1/JobShield-AI.git
```

2. Open the project folder:

```bash
cd JobShield-AI
```

3. Create a virtual environment:

```bash
python -m venv venv
```

4. Activate the virtual environment on Windows:

```bash
venv\Scripts\activate
```

5. Install the required dependencies:

```bash
pip install -r requirements.txt
```

6. Start the Flask website:

```bash
python app.py
```

7. Open the website in your browser:

```text
http://127.0.0.1:5000
```

## Deployment

JobShield AI is deployed using Render as a Python Web Service.

- Hosting Platform: Render
- Deployment Type: Web Service
- Backend: Flask
- Production Server: Gunicorn
- Region: Singapore
- Hosting Plan: Free

**Live URL:** https://jobshield-ai-1yik.onrender.com

Note: The free hosting instance may spin down after periods of inactivity. The first request after inactivity may take longer to load.

## Important Disclaimer

JobShield AI is an educational machine learning project. Its predictions and rule-based warning indicators are automated risk estimates and do not confirm whether a job advertisement or employer is fraudulent.

The model was trained on a historical dataset. Its performance on current real-world recruitment scams may differ.

Always verify employers, company information, and job opportunities independently.

## Author

Developed as an individual machine learning project.