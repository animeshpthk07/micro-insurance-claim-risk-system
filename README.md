# Micro Insurance Claim Risk and Anomaly Detection System

## 👤 Team Members
* Animesh Pathak

## 🎯 Problem Statement
Insurance teams cannot manually inspect every claim in detail. This project builds a working decision-support solution that flags suspicious or abnormal claims for human review, helping reduce operational risk while ensuring claims are reviewed responsibly.

## 📊 Dataset / Reference Source
* **Name:** Synthetic Insurance Fraud Dataset (Inspired by Kaggle's [Insurance Fraud Detection](https://www.kaggle.com/datasets/arpan129/insurance-fraud-detection))
* **Details:** Due to access limitations, a synthetic starter dataset of 3,000 records was generated using Python. It includes claim, policy, incident, and customer fields (Age, Premium, Claim Amount, Past Claims, Police Report, Witnesses) to predict anomaly risk.

## 🛠️ Tools Used
* **Languages & Libraries:** Python, Pandas, NumPy, Scikit-Learn (Random Forest), Imbalanced-learn (SMOTE)
* **Deployment:** Streamlit Community Cloud
* **Version Control:** GitHub

## 🔄 Project Workflow
1. **Data Preparation:** Generated synthetic insurance claim records and handled class imbalance using SMOTE.
2. **Modeling:** Trained a Random Forest classifier to identify anomalous/fraudulent claims.
3. **Evaluation:** Validated the model using confusion matrices, feature importance, and test scenarios.
4. **Decision Support:** Designed a workflow to map probabilities into actionable Risk Tiers (High, Medium, Low) and generate reason codes.
5. **Deployment:** Built a live Streamlit web application.

## 🧠 AI / ML Component
A **Random Forest Classification model** acts as the core anomaly detection engine. To handle the highly imbalanced nature of insurance fraud (where most claims are legitimate), **SMOTE (Synthetic Minority Over-sampling Technique)** was used. 

Instead of just outputting a probability score, the system translates the AI output into a **human-review workflow** by assigning Risk Tiers and generating **reason codes** (e.g., "High claim value" or "Zero third-party witnesses present") so the claims adjuster knows exactly *why* it was flagged.

## 🚀 How to Run the Project
The project is deployed live on Streamlit! 
* **Live Demo:** [Micro Insurance Fraud Detector](https://micro-insurance-claim-risk-system-ov25vqhqu7yhyhypcpup9e.streamlit.app/)

*(To run locally):*
1. Clone this repository.
2. Install dependencies: `pip install -r requirements.txt`
3. Run the app: `streamlit run app.py`

## 📈 Results and Insights
* **Model Performance:** Achieved an accuracy of **99.61%** and a ROC-AUC score of **0.9999**.
* **Key Insights:** The most significant drivers of fraud anomalies were High Claim Amounts, Frequent Past Claims, and a lack of official Police Reports or Witnesses.

## ⚠️ Limitations & Responsible Use
* **Limitations:** The model is trained on synthetic data and specific parameters. Real-world fraud patterns evolve constantly and may include complex fraud rings not captured here.
* **Responsible Use:** This AI system is strictly a *decision-support* tool. It should **never** be used to automatically deny a claim. High-risk flags must always be routed to a human Special Investigations Unit (SIU) to ensure fair and unbiased assessment.

## 🔮 Future Improvements
* Integrate real-world, large-scale insurance datasets.
* Add Natural Language Processing (NLP) to analyze adjuster notes or witness statements.
* Build an interactive dashboard for claims managers to view portfolio-level fraud trends.
