# JobShield AI – Fake Job and Recruitment Scam Detector

## About the Project

JobShield AI is a machine learning-based website designed to analyse job advertisements and identify potentially fraudulent recruitment posts.

## Key Features
- Machine learning-based fraud prediction
- Fraud probability estimation
- Classification threshold of 0.25
- Rule-based suspicious indicator detection
- User-friendly website interface

## Technologies Used
- Python
- Flask
- Scikit-learn
- TF-IDF
- Calibrated Linear SVM
- Joblib
- HTML, CSS and JavaScript

## Model Evaluation

| Metric | Score |
|---|---:|
| Accuracy | 99.03% |
| Precision | 90.00% |
| Recall | 90.00% |
| F1 Score | 90.00% |
| ROC-AUC | 99.03% |
| Average Precision | 95.34% |

## Installation

1. Clone the GitHub repository.
2. Open the project folder.
3. Create a virtual environment using `python -m venv venv`.
4. Activate it using `venv\\Scripts\\activate` on Windows.
5. Install dependencies using `pip install -r requirements.txt`.
6. Start the website using `python app.py`.
7. Open http://127.0.0.1:5000 in your browser.

## Important Note

Predictions and warning indicators are automated assessments, not proof of fraud. Always verify employers independently.

## Author

Developed as an individual machine learning project.