import streamlit as st
from utils.risk import calculate_risk


def risk_page():

    st.title("🤰 Pregnancy Risk Analyzer")

    age = st.number_input(
        "Age",
        18,
        50,
        25
    )

    trimester = st.selectbox(
        "Trimester",
        [
            "1st",
            "2nd",
            "3rd"
        ]
    )

    bp = st.number_input(
        "Blood Pressure (Systolic)",
        80,
        220,
        120
    )

    fever = st.checkbox("Fever")

    bleeding = st.checkbox("Bleeding")

    symptoms = st.multiselect(
        "Symptoms",
        [
            "Dizziness",
            "Severe Headache",
            "Blurred Vision",
            "Vomiting",
            "Reduced Baby Movement",
            "Swelling",
            "Abdominal Pain"
        ]
    )

    if st.button("Analyze Risk"):

        level, score = calculate_risk(
            bp,
            fever,
            bleeding,
            symptoms
        )

        st.subheader("Analysis Result")

        if level == "Low":

            st.success(f"🟢 Low Risk ({score}%)")

        elif level == "Moderate":

            st.warning(f"🟠 Moderate Risk ({score}%)")

        else:

            st.error(f"🔴 High Risk ({score}%)")

        st.divider()

        st.subheader("Recommendations")

        if level == "Low":

            st.write("✅ Stay hydrated")
            st.write("✅ Continue a healthy diet")
            st.write("✅ Attend regular prenatal checkups")

        elif level == "Moderate":

            st.write("⚠ Monitor symptoms")
            st.write("⚠ Visit your doctor within 24 hours")
            st.write("⚠ Check blood pressure regularly")

        else:

            st.write("🚑 Seek immediate medical attention")
            st.write("🚑 Visit the nearest hospital immediately")
            st.write("🚑 Contact emergency services if symptoms worsen")