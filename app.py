# 1. IMPORT THE REQUIRED LIBRARIES
# ============================================================

# Streamlit creates the interactive web application.
import streamlit as st

# Joblib loads the saved preprocessor and trained model.
import joblib

# Pandas organises customer answers into a DataFrame.
import pandas as pd



# 2. CONFIGURE THE STREAMLIT PAGE

# Page configuration must come before other Streamlit commands.
st.set_page_config(
    page_title="Customer Churn Prediction",
    page_icon="📊",
    layout="wide"
)


# ============================================================
# 3. APPLY THE APPLICATION STYLING
# ============================================================

st.markdown("""
<style>

/* Main application background */
.stApp {
    background: linear-gradient(135deg, #F4F7FB 0%, #EAF2FF 100%);
}

/* Main content area */
.block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
    max-width: 1200px;
}

/* Main title */
h1 {
    color: #102A43 !important;
    font-weight: 800 !important;
    letter-spacing: -1px;
}

/* Section headings */
h2, h3 {
    color: #173B57 !important;
    font-weight: 700 !important;
}

/* General text */
p, label {
    color: #40566F;
}

/* Input fields */
div[data-baseweb="select"] > div {
    border-radius: 10px;
    border: 1px solid #D5DFEB;
    background-color: white;
}

div[data-baseweb="input"] {
    border-radius: 10px;
}

/* Prediction button */
.stButton > button {
    background: linear-gradient(90deg, #087F8C, #2563EB);
    color: white;
    border: none;
    border-radius: 12px;
    padding: 0.7rem 1.5rem;
    font-weight: 700;
    font-size: 16px;
    width: 100%;
    transition: 0.3s ease;
}

/* Button hover effect */
.stButton > button:hover {
    background: linear-gradient(90deg, #066570, #1746A2);
    color: white;
    border: none;
    transform: translateY(-2px);
}

/* Customer information table */
[data-testid="stDataFrame"] {
    border: 1px solid #D5DFEB;
    border-radius: 12px;
    overflow: hidden;
}

/* Success messages */
[data-testid="stAlert"] {
    border-radius: 12px;
}

/* Horizontal separators */
hr {
    border-top: 1px solid #D5DFEB;
}

</style>
""", unsafe_allow_html=True)



# ============================================================
# 4. DISPLAY THE APPLICATION HEADER AND INTRODUCTION
# ============================================================

st.markdown("""
<div style="
    background: linear-gradient(120deg, #102A43, #087F8C);
    padding: 35px;
    border-radius: 18px;
    margin-bottom: 25px;
">
    <h1 style="color: white; margin-bottom: 10px;">
        Customer Churn Intelligence
    </h1>
    <p style="color: #E0F2FE; font-size: 17px; margin-bottom: 0;">
        Predict customer behaviour, identify churn risks,
        and support smarter customer retention decisions.
    </p>
</div>
""", unsafe_allow_html=True)

# ============================================================
# 5. LOAD THE SAVED PREPROCESSOR AND TRAINED MODEL
# ============================================================

# The preprocessor prepares new customer information in the same way
# as the data used when the model was trained.
preprocessor = joblib.load("churn_preprocessor.pkl")

# Load the trained Logistic Regression model.
model = joblib.load("churn_model.pkl")

# Confirm that both saved files have loaded successfully.
st.success("Churn prediction model loaded successfully!")


# ============================================================
# 6. COLLECT CUSTOMER PROFILE INFORMATION
# ============================================================

st.subheader("1. Customer Profile")
st.markdown("### 👤 Personal Information")
st.caption("Tell us a little about the customer.")

# Use two columns to organise the personal information fields.
col1, col2 = st.columns(2)

with col1:
    gender = st.selectbox(
        "Gender",
        ["Female", "Male"]
    )

    senior_citizen = st.selectbox(
        "Is the customer a senior citizen?",
        ["No", "Yes"]
    )

with col2:
    partner = st.selectbox(
        "Does the customer have a partner?",
        ["Yes", "No"]
    )

    dependents = st.selectbox(
        "Does the customer have dependents?",
        ["Yes", "No"]
    )


# ============================================================
# 7. COLLECT PHONE AND INTERNET SERVICE INFORMATION
# ============================================================

st.markdown("---")
st.markdown("### 2. 📡 Services & Subscriptions")
st.caption("Select the services currently used by the customer.")

col1, col2 = st.columns(2)

with col1:
    phone_service = st.selectbox(
        "Does the customer have phone service?",
        ["Yes", "No"],
        key="phone_service"
    )

    multiple_lines = st.selectbox(
        "Does the customer have multiple phone lines?",
        ["No", "Yes", "No phone service"],
        key="multiple_lines"
    )

with col2:
    internet_service = st.selectbox(
        "Internet Service Type",
        ["DSL", "Fiber optic", "No"],
        key="internet_service"
    )


# ============================================================
# 8. COLLECT ADDITIONAL INTERNET SERVICE INFORMATION
# ============================================================

st.markdown("---")
st.markdown("### 3. 🛡️ Additional Internet Services")
st.caption("Select the additional services subscribed to by the customer.")

col1, col2 = st.columns(2)

with col1:
    online_security = st.selectbox(
        "Online Security",
        ["Yes", "No", "No internet service"],
        key="online_security"
    )

    online_backup = st.selectbox(
        "Online Backup",
        ["Yes", "No", "No internet service"],
        key="online_backup"
    )

    device_protection = st.selectbox(
        "Device Protection",
        ["Yes", "No", "No internet service"],
        key="device_protection"
    )

with col2:
    tech_support = st.selectbox(
        "Tech Support",
        ["Yes", "No", "No internet service"],
        key="tech_support"
    )

    streaming_tv = st.selectbox(
        "Streaming TV",
        ["Yes", "No", "No internet service"],
        key="streaming_tv"
    )

    streaming_movies = st.selectbox(
        "Streaming Movies",
        ["Yes", "No", "No internet service"],
        key="streaming_movies"
    )


# ============================================================
# 9. COLLECT CONTRACT AND PAYMENT INFORMATION
# ============================================================

st.subheader("4. 💳 Contract and Payment Information")

col1, col2, col3 = st.columns(3)

with col1:
    contract = st.selectbox(
        "Contract Type",
        ["Month-to-month", "One year", "Two year"],
        key="contract"
    )

with col2:
    paperless_billing = st.selectbox(
        "Does the customer use paperless billing?",
        ["Yes", "No"],
        key="paperless_billing"
    )

with col3:
    payment_method = st.selectbox(
        "Payment Method",
        [
            "Electronic check",
            "Mailed check",
            "Bank transfer (automatic)",
            "Credit card (automatic)"
        ],
        key="payment_method"
    )


# ============================================================
# 10. COLLECT CUSTOMER ACCOUNT INFORMATION
# ============================================================

st.subheader("5. 📊 Customer Account Information")

col1, col2, col3 = st.columns(3)

with col1:
    tenure = st.number_input(
        "Customer Tenure (Months)",
        min_value=0,
        max_value=72,
        value=12
    )

with col2:
    monthly_charges = st.number_input(
        "Monthly Charges ($)",
        min_value=0.0,
        value=70.0,
        step=1.0
    )

with col3:
    total_charges = st.number_input(
        "Total Charges ($)",
        min_value=0.0,
        value=840.0,
        step=10.0
    )


# ============================================================
# 11. CONVERT AND ORGANISE THE CUSTOMER'S ANSWERS
# ============================================================

# The model was trained with SeniorCitizen represented numerically:
# 1 means Yes and 0 means No.
senior_citizen_value = 1 if senior_citizen == "Yes" else 0

# Create a one-row DataFrame containing the 19 model features.
# The column names and order must match the model's training features.
customer_data = pd.DataFrame({
    "gender": [gender],
    "SeniorCitizen": [senior_citizen_value],
    "Partner": [partner],
    "Dependents": [dependents],
    "tenure": [tenure],
    "PhoneService": [phone_service],
    "MultipleLines": [multiple_lines],
    "InternetService": [internet_service],
    "OnlineSecurity": [online_security],
    "OnlineBackup": [online_backup],
    "DeviceProtection": [device_protection],
    "TechSupport": [tech_support],
    "StreamingTV": [streaming_tv],
    "StreamingMovies": [streaming_movies],
    "Contract": [contract],
    "PaperlessBilling": [paperless_billing],
    "PaymentMethod": [payment_method],
    "MonthlyCharges": [monthly_charges],
    "TotalCharges": [total_charges]
})


# ============================================================
# 12. DISPLAY A PREVIEW OF THE CUSTOMER INFORMATION
# ============================================================

# Make a separate copy for display so customer_data retains the numeric
# SeniorCitizen value required by the model.
display_data = customer_data.copy()

# Show Yes/No in the preview instead of the model's 1/0 representation.
display_data["SeniorCitizen"] = display_data["SeniorCitizen"].map({
    1: "Yes",
    0: "No"
})

# Arrange the columns in the same presentation order as app3.py.
display_data = display_data[[
    "gender",
    "SeniorCitizen",
    "Partner",
    "Dependents",
    "tenure",
    "PhoneService",
    "MultipleLines",
    "InternetService",
    "OnlineSecurity",
    "OnlineBackup",
    "DeviceProtection",
    "TechSupport",
    "StreamingTV",
    "StreamingMovies",
    "Contract",
    "PaperlessBilling",
    "PaymentMethod",
    "MonthlyCharges",
    "TotalCharges"
]]

st.markdown("---")
st.markdown("### 👥 Customer Information Preview")
st.caption("Review the customer's details before generating a churn prediction.")

st.dataframe(
    display_data,
    hide_index=True,
    width="stretch"
)


# ============================================================
# 13. GENERATE THE CUSTOMER CHURN PREDICTION
# ============================================================

st.markdown("---")
st.markdown("### 🔮 Customer Churn Prediction")
st.caption("Analyse the customer's information to estimate their likelihood of leaving.")

if st.button("🚀 Predict Customer Churn", width="stretch"):

    # Transform the customer's information using the fitted preprocessor.
    prepared_customer = preprocessor.transform(customer_data)

    # Get the probability of Churn = Yes for this customer.
    churn_probability = model.predict_proba(prepared_customer)[0][1]

    # Apply the selected 30% threshold to classify churn risk.
    if churn_probability >= 0.30:
        prediction = "Yes"
        risk_level = "High Risk"
        result_color = "#DC2626"
        result_icon = "⚠️"
    else:
        prediction = "No"
        risk_level = "Low Risk"
        result_color = "#059669"
        result_icon = "✅"

# Display the prediction results.
    st.markdown("---")
    st.markdown("### 📊 Prediction Results")

    with st.container(border=True):

        st.markdown("**CUSTOMER CHURN PROBABILITY**")

        st.markdown(
            f"<h1 style='color: {result_color}; margin: 0;'>{churn_probability:.2%}</h1>",
            unsafe_allow_html=True
        )

        st.progress(float(churn_probability))
        st.divider()

        st.markdown("**CHURN PREDICTION**")
        st.markdown(f"## {result_icon} {prediction}")

        st.markdown(f"**Risk Category:** {risk_level}")
        st.divider()

        # Give a retention recommendation based on the prediction.
        st.markdown("**💡 RETENTION RECOMMENDATION**")

        if prediction == "Yes":
            st.warning(
                "Contact this customer to understand their concerns. "
                "Review their service experience and consider a suitable "
                "retention offer."
            )
        else:
            st.success(
                "Maintain the current service experience. "
                "Continue monitoring customer satisfaction and engagement "
                "to help prevent future churn."
            )


# 14. APPLICATION INFORMATION AND PREDICTION DISCLAIMER

st.markdown("---")
st.markdown("### ℹ️ About This Application")

st.info(
    "This application uses Logistic Regression, a machine-learning "
    "algorithm, to estimate the likelihood of customer churn "
    "based on customer information."
)

st.caption(
    "Disclaimer: Predictions are estimates based on patterns in "
    "historical data. They should support customer-retention "
    "decisions and not replace individual customer assessment."
)