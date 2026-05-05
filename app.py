import streamlit as st
import pandas as pd
from sklearn.linear_model import LinearRegression, LogisticRegression
from src.db_connection import get_connection

st.set_page_config(page_title="Student Intelligence System", layout="wide")

# Custom UI styling
st.markdown("""
<style>
body {background-color: #0e1117;}
.title {
    font-size: 38px;
    font-weight: 700;
    color: white;
}
.subtitle {
    color: #9ca3af;
    margin-bottom: 20px;
}
.card {
    background: #161b22;
    padding: 20px;
    border-radius: 12px;
    box-shadow: 0px 4px 12px rgba(0,0,0,0.4);
}
.big-number {
    font-size: 28px;
    font-weight: bold;
}
.pass {color: #22c55e;}
.fail {color: #ef4444;}
</style>
""", unsafe_allow_html=True)

# Load dataset from MySQL
@st.cache_data
def load_data():
    conn = get_connection()
    df = pd.read_sql(
        "SELECT study_hours, sleep_hours, attendance, grades, pass_fail FROM performance",
        conn
    )
    conn.close()
    return df

df = load_data()

# Train regression and classification models
X = df[["study_hours", "sleep_hours", "attendance"]]
reg_model = LinearRegression().fit(X, df["grades"])
clf_model = LogisticRegression(max_iter=1000).fit(X, df["pass_fail"])

# Application header
st.markdown('<div class="title">🎓 Student Intelligence System</div>', unsafe_allow_html=True)
st.markdown('<div class="subtitle">Predict performance using machine learning</div>', unsafe_allow_html=True)

# Layout configuration
left, right = st.columns([1, 2])

# Input section
with left:
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.markdown("### Input Features")

    study_hours = st.slider("Study Hours", 0.0, 12.0, 5.0)
    sleep_hours = st.slider("Sleep Hours", 0.0, 12.0, 7.0)
    attendance = st.slider("Attendance (%)", 0.0, 100.0, 60.0)

    predict = st.button("Predict", use_container_width=True)
    st.markdown('</div>', unsafe_allow_html=True)

# Prediction output section
with right:
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.markdown("### Prediction Results")

    if predict:
        input_df = pd.DataFrame(
            [[study_hours, sleep_hours, attendance]],
            columns=["study_hours", "sleep_hours", "attendance"]
        )

        grade = reg_model.predict(input_df)[0]
        status = clf_model.predict(input_df)[0]

        col1, col2 = st.columns(2)

        col1.markdown(f"""
        <div class="card">
            <div>Predicted Grade</div>
            <div class="big-number">{grade:.2f}</div>
        </div>
        """, unsafe_allow_html=True)

        label = "PASS" if status == 1 else "FAIL"
        color = "pass" if status == 1 else "fail"

        col2.markdown(f"""
        <div class="card">
            <div>Status</div>
            <div class="big-number {color}">{label}</div>
        </div>
        """, unsafe_allow_html=True)

    else:
        st.info("Enter input values and click Predict")

    st.markdown('</div>', unsafe_allow_html=True)
