import streamlit as st
import joblib
import pandas as pd
import os

st.set_page_config(
    page_title="Loan Approval App",
    page_icon="🏦"
)

model = joblib.load(os.path.join(os.path.dirname(__file__), 'loan_model.pkl'))

st.title("Loan Approval checker")
st.divider()
col1,col2=st.columns(2)

with col1:
    st.subheader("Personal Info")
    dependents    = st.number_input("No. of Dependents", min_value=0, max_value=10, value=0)
    education     = st.selectbox("Education", ["Graduate", "Not Graduate"])
    self_employed = st.selectbox("Self Employed?", ["No", "Yes"])
    cibil_score   = st.slider("CIBIL Score", min_value=300, max_value=900, value=650)

with col2:
    st.subheader("Financial Info")
    income      = st.number_input("Annual Income (Rs)", min_value=0, value=500000)
    loan_amount = st.number_input("Loan Amount (Rs)", min_value=0, value=1000000)
    loan_term   = st.number_input("Loan Term (months)", min_value=1, max_value=360, value=12)
    res_assets  = st.number_input("Residential Assets (Rs)", min_value=0, value=0)
    com_assets  = st.number_input("Commercial Assets (Rs)", min_value=0, value=0)
    lux_assets  = st.number_input("Luxury Assets (Rs)", min_value=0, value=0)
    bank_assets = st.number_input("Bank Assets (Rs)", min_value=0, value=0)

st.divider()

if st.button("Check Loan Status", type="primary", use_container_width=True):
    input_df = pd.DataFrame([{
        'loan_id'                  : 0,
        'no_of_dependents'         : int(dependents),
        'education'                : education,
        'self_employed'            : self_employed,
        'income_annum'             : float(income),
        'loan_amount'              : float(loan_amount),
        'loan_term'                : int(loan_term),
        'cibil_score'              : int(cibil_score),
        'residential_assets_value' : float(res_assets),
        'commercial_assets_value'  : float(com_assets),
        'luxury_assets_value'      : float(lux_assets),
        'bank_asset_value'         : float(bank_assets),
    }])

    result = model.predict(input_df)[0]

    if 'Approved' in str(result):
        st.success("✅ Loan Approved!")
        st.balloons()
    else:
        st.error("❌ Loan Rejected")