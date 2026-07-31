import streamlit as st
import pandas as pd
import joblib

# --- Configuration ---
st.set_page_config(page_title="Micro Insurance Fraud Detector", layout="wide")

# --- Load Model ---
@st.cache_resource
def load_model():
    return joblib.load('rf_fraud_model.pkl')

model = load_model()

# --- Prediction Logic ---
feature_cols = ['Customer_Age', 'Policy_Annual_Premium', 'Claim_Amount', 
                'Past_Claims_Count', 'Police_Report_Filed', 'Witnesses_Present']

def generate_fraud_assessment(claim_row):
    features_df = pd.DataFrame([claim_row], columns=feature_cols)
    prob = model.predict_proba(features_df)[0][1]
    
    # Suspicious Claim Tiering
    if prob >= 0.75:
        tier = "HIGH RISK ANOMALY (Investigator Required)"
        action = "Freeze claim payout. Assign to Special Investigations Unit (SIU)."
        color = "red"
    elif prob >= 0.40:
        tier = "MEDIUM RISK (Review Required)"
        action = "Request additional documentation and verify witness statements."
        color = "orange"
    else:
        tier = "LOW RISK (Fast-Track)"
        action = "Approve for automated claim settlement."
        color = "green"
        
    # Reason Codes (Explainability)
    reasons = []
    if claim_row['Claim_Amount'] > 50000:
        reasons.append(f"High claim value (${claim_row['Claim_Amount']:,})")
    if claim_row['Past_Claims_Count'] >= 3:
        reasons.append(f"Frequent past claims ({claim_row['Past_Claims_Count']} on record)")
    if claim_row['Police_Report_Filed'] == 0:
        reasons.append("No official police report filed for the incident")
    if claim_row['Witnesses_Present'] == 0:
        reasons.append("Zero third-party witnesses present")
        
    if not reasons:
        reasons.append("Standard claim metrics; no major anomalies detected")
        
    return {
        "Fraud Probability": f"{prob*100:.1f}%",
        "Risk Tier": tier,
        "Recommended Action": action,
        "Anomaly Reason Codes": reasons,
        "Color": color
    }

# --- Streamlit UI ---
st.title("Micro Insurance Claim Risk & Anomaly Detector")
st.markdown("Decision-support tool for flagging suspicious insurance claims for human review.")

st.sidebar.header("Claim Details")

# Input fields based on your dataset
age = st.sidebar.number_input("Customer Age", min_value=18, max_value=100, value=35)
premium = st.sidebar.number_input("Policy Annual Premium ($)", min_value=100, value=1200)
claim_amount = st.sidebar.number_input("Claim Amount ($)", min_value=0, value=85000)
past_claims = st.sidebar.number_input("Past Claims Count", min_value=0, value=4)
police_report = st.sidebar.selectbox("Police Report Filed?", options=["Yes", "No"])
witnesses = st.sidebar.selectbox("Number of Witnesses", options=[0, 1, 2, 3])

if st.sidebar.button("Analyze Claim"):
    # Convert UI text to model numeric inputs
    police_val = 1 if police_report == "Yes" else 0
    
    input_data = {
        'Customer_Age': age,
        'Policy_Annual_Premium': premium,
        'Claim_Amount': claim_amount,
        'Past_Claims_Count': past_claims,
        'Police_Report_Filed': police_val,
        'Witnesses_Present': witnesses
    }
    
    # Get assessment
    assessment = generate_fraud_assessment(input_data)
    
    # Display Results
    st.subheader("Claim Risk Assessment")
    
    col1, col2 = st.columns(2)
    with col1:
        st.metric("Fraud Probability", assessment["Fraud Probability"])
    
    st.markdown(f"**Risk Tier:** <span style='color:{assessment['Color']}'>{assessment['Risk Tier']}</span>", unsafe_allow_html=True)
    st.markdown(f"**Recommended Action:** {assessment['Recommended Action']}")
    
    st.markdown("**Anomaly Reason Codes:**")
    for reason in assessment["Anomaly Reason Codes"]:
        st.markdown(f"- {reason}")
